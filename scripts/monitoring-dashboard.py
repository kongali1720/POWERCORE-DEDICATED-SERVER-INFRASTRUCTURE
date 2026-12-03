#!/usr/bin/env python3
"""POWERCORE local read-only Linux monitoring dashboard."""
import argparse
import json
import os
import shutil
import subprocess
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "monitoring" / "dashboard.html"


def run_status(args):
    try:
        p = subprocess.run(args, capture_output=True, text=True,
                           timeout=3, check=False)
        value = (p.stdout or p.stderr).strip()
        return value.splitlines()[0][:160] if value else (
            "active" if p.returncode == 0 else "unavailable"
        )
    except (OSError, subprocess.TimeoutExpired):
        return "unavailable"


def cpu_snapshot():
    fields = Path("/proc/stat").read_text().splitlines()[0].split()[1:]
    values = [int(x) for x in fields]
    return sum(values), values[3] + (values[4] if len(values) > 4 else 0)


def cpu_percent():
    try:
        total1, idle1 = cpu_snapshot()
        time.sleep(0.25)
        total2, idle2 = cpu_snapshot()
        delta = total2 - total1
        return round(100 * (delta - idle2 + idle1) / delta, 1) if delta else 0
    except (OSError, ValueError, IndexError):
        return None


def collect_metrics():
    data = {
        "hostname": os.uname().nodename,
        "platform": os.uname().sysname,
        "timestamp": int(time.time()),
        "cpu_percent": cpu_percent(),
    }

    try:
        mem = {}
        for line in Path("/proc/meminfo").read_text().splitlines():
            key, value = line.split(":", 1)
            mem[key] = int(value.strip().split()[0]) * 1024
        total = mem["MemTotal"]
        available = mem.get("MemAvailable", mem.get("MemFree", 0))
        used = total - available
        data["memory"] = {
            "total": total,
            "used": used,
            "percent": round(100 * used / total, 1) if total else None,
        }
    except (OSError, ValueError, KeyError, IndexError):
        data["memory"] = None

    try:
        disk = shutil.disk_usage("/")
        data["disk"] = {
            "total": disk.total,
            "used": disk.used,
            "free": disk.free,
            "percent": round(100 * disk.used / disk.total, 1)
                       if disk.total else None,
        }
    except OSError:
        data["disk"] = None

    try:
        data["uptime_seconds"] = int(
            float(Path("/proc/uptime").read_text().split()[0])
        )
    except (OSError, ValueError, IndexError):
        data["uptime_seconds"] = None

    data["services"] = {
        "ssh": run_status(["systemctl", "is-active", "ssh"]),
        "firewall": run_status(["ufw", "status"]),
    }

    try:
        result = subprocess.run(
            ["ss", "-lnt"], capture_output=True,
            text=True, timeout=3, check=False
        )
        data["listening_tcp"] = [
            line.split()[3]
            for line in result.stdout.splitlines()[1:]
        ][:40]
    except (OSError, subprocess.TimeoutExpired):
        data["listening_tcp"] = []

    return data


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/metrics":
            body = json.dumps(collect_metrics()).encode()
            content_type = "application/json; charset=utf-8"
        elif self.path in ("/", "/dashboard.html"):
            try:
                body = HTML.read_bytes()
            except OSError:
                self.send_error(500, "Dashboard asset missing")
                return
            content_type = "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


def main():
    parser = argparse.ArgumentParser(
        description="POWERCORE local read-only host dashboard"
    )
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        assert HTML.is_file(), f"Missing dashboard asset: {HTML}"
        data = collect_metrics()
        assert "cpu_percent" in data
        assert "memory" in data
        assert "disk" in data
        print("[PASS] Dashboard asset and metric collector validated.")
        return

    if args.host not in ("127.0.0.1", "::1", "localhost"):
        parser.error("Only loopback binding is allowed in this release.")

    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"POWERCORE dashboard: http://{args.host}:{args.port}")
    print("Read-only mode. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping dashboard.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
