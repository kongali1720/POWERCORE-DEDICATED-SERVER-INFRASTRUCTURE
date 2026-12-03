# POWERCORE Monitoring Dashboard

## Purpose

The initial dashboard is a local, read-only Linux host monitor. It displays:

- CPU utilization
- Memory utilization
- Root filesystem usage
- System uptime
- SSH service status
- UFW firewall status
- Listening TCP sockets

It is an operational helper, not an alerting platform, security audit,
or proof of production availability.

## Requirements

- Linux host
- Python 3.10 or newer
- Linux `/proc` filesystem
- Optional utilities: `systemctl`, `ufw`, and `ss`

No third-party Python packages are required.

## Run locally

From the repository root:

```bash
python3 scripts/monitoring-dashboard.py --self-test
python3 scripts/monitoring-dashboard.py
```

Open http://127.0.0.1:8765 in a browser.
Stop the server with Ctrl+C.

The server binds to loopback only. The initial release rejects
non-loopback addresses. Do not expose this unauthenticated dashboard
to a public interface or reverse proxy.

## Safety and data boundaries

- The collector reads system counters and runs status/socket queries.
- It does not change firewall rules, SSH configuration, services,
  files, or system packages.
- CPU is sampled over a short interval.
- Other values are point-in-time readings.
- Missing utilities are reported as unavailable.
- Treat listening socket information as internal operational data.

## Validation

```bash
python3 scripts/monitoring-dashboard.py --self-test
python3 -m py_compile scripts/monitoring-dashboard.py
```

The self-test validates the dashboard asset and expected metric fields.
It does not certify the host or prove remote availability.

## Deployment status

This is a local dashboard implementation. It has not been installed
or deployed to the POWERCORE VPS. Do not describe it as live VPS
monitoring until the correct VPS has been connected and a separately
reviewed deployment has been completed.
