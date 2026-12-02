# POWERCORE — Infrastructure Overview

## 1. Project Purpose

POWERCORE documents a dedicated server infrastructure environment, including server specifications, network architecture, access management, and security controls.

## 2. Server Profile

| Component | Information |
|---|---|
| Public IPv4 | 103.247.11.188 |
| Operating System | Ubuntu 22.04.5 LTS |
| Virtualization | KVM |
| Architecture | x86-64 |
| vCPU | 1 |
| Memory | 2 GB RAM |
| Storage | 40 GB |

## 3. Network and Access

- SSH service listens on TCP port 22.
- Firewall uses a default-deny incoming policy.
- Outbound connections are allowed.
- SSH access has been tested from an authorized network source.
- Administrative source restrictions are intentionally excluded from this public document.

## 4. Service Status

| Service | Status |
|---|---|
| Operating System | Installed |
| SSH | Listening and access tested |
| UFW Firewall | Active |
| SFTP | Not yet end-to-end tested |
| Nginx | Not yet deployed |
| API / FastAPI | Not yet deployed |
| HTTPS Endpoint | Not yet deployed |

## 5. Documentation Scope

This repository covers:

- Server identification and specifications
- Network and connectivity architecture
- Firewall and SSH security baseline
- Service deployment planning
- Operational verification records

## 6. Security Notice

This repository is public documentation. Do not publish passwords, private keys, access tokens, internal IP addresses, router credentials, or other sensitive configuration.

Server connectivity and infrastructure specifications do not constitute proof of funds, payment authorization, bank confirmation, or settlement capability.
