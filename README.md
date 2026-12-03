<p align="center">
  <img src="assets/powercore-neon-server-infrastructure.png"
       width="100%"
       alt="POWERCORE Dedicated Server Infrastructure by KONGALI1720">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Header">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Engineering Banner">
</p>

<h1 align="center">POWERCORE — Dedicated Server Infrastructure</h1>

<p align="center">
  <strong>PUBLIC SERVER IDENTIFICATION · NETWORK ENGINEERING · SECURE CONNECTIVITY</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/POWERCORE-DEDICATED_SERVER-0A2540?style=for-the-badge">
  <img src="https://img.shields.io/badge/INFRASTRUCTURE-NETWORK_ENGINEERING-198754?style=for-the-badge">
  <img src="https://img.shields.io/badge/PLATFORM-UBUNTU_22.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white">
  <img src="https://img.shields.io/badge/SECURITY-SSH_FIREWALL-0057B8?style=for-the-badge">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/STATUS-DOCUMENTATION_ACTIVE-success?style=flat-square">
  <img src="https://img.shields.io/badge/MAINTAINED-BY_KONGALI1720-blue?style=flat-square">
  <img src="https://img.shields.io/badge/FORMAT-HTML5%20%7C%20MARKDOWN-orange?style=flat-square">
</p>


<p align="center">
  <a href="https://kongali1720.github.io/POWERCORE-DEDICATED-SERVER-INFRASTRUCTURE/">
    <img src="https://img.shields.io/badge/POWERCORE-WEBSITE%20LIVE-00C853?style=for-the-badge&logo=githubpages&logoColor=white" alt="POWERCORE Website Live">
  </a>
</p>

---

## ⚡ Overview

**POWERCORE** is a dedicated server infrastructure documentation project focused on server identification, network architecture, access control, firewall management, and secure connectivity.

This repository provides a public technical reference for the documented infrastructure. It separates verified server capabilities from services that remain planned, undeployed, or pending verification.

## 🧭 Documentation Navigation

| Document | Description |
|---|---|
| [Network Architecture](docs/NETWORK-ARCHITECTURE.md) | Network topology, security boundaries, service readiness, and verification |
| [Deployment Guide](docs/DEPLOYMENT-GUIDE.md) | Deployment procedures, service verification, backup, rollback, and operational readiness |
| [Infrastructure Overview](docs/INFRASTRUCTURE-OVERVIEW.md) | Server profile, network access summary, and infrastructure service status |
| [Monitoring Dashboard](docs/MONITORING-DASHBOARD.md) | Local read-only CPU, memory, disk, uptime, SSH, UFW, and TCP socket dashboard |
| [Monitoring & Maintenance](docs/MONITORING-AND-MAINTENANCE.md) | CPU, memory, storage, SSH, firewall, logs, backups, and operational health reviews |
| [Security Baseline](docs/SECURITY-BASELINE.md) | Firewall controls, SSH administration, secrets management, and security practices |

## 🌐 Public Server Identification

| Component | Information |
|---|---|
| Public Server IPv4 | `103.247.11.188` |
| Platform | Dedicated VPS |
| Operating System | Ubuntu 22.04.5 LTS |
| Virtualization | KVM |
| Architecture | x86-64 |
| Compute | 1 vCPU / 2 GB RAM |
| Storage | 40 GB |

**Note:** Publishing a public IP address does not imply that every service is enabled or publicly accessible.

## 🧱 Infrastructure Scope

- Dedicated VPS identification and system inventory.
- Network architecture and connectivity documentation.
- SSH access-control and firewall policy documentation.
- Secure file-transfer service planning and verification.
- API and HTTPS service deployment planning.
- Infrastructure verification and change records.

## 🔐 Security Principles

- Restrict administrative access to authorized sources.
- Protect passwords, API tokens, and private keys.
- Keep private network information out of public documentation.
- Apply firewall rules according to verified service requirements.
- Expose only services that are required.
- Verify services before declaring production readiness.
- Separate public documentation from internal operational records.

## 🧪 Verification Status

The documented initial infrastructure inspection confirmed:

- Host firewall is active.
- SSH is listening on TCP port 22.
- Administrative SSH access was successfully tested from the configured network source.

SFTP remains pending end-to-end verification. Nginx, API/FastAPI, and public HTTPS application endpoints have not been deployed.

See the [Network Architecture](docs/NETWORK-ARCHITECTURE.md) for the detailed service-readiness table and planned infrastructure diagram.

## 📁 Repository Structure

```text
POWERCORE-DEDICATED-SERVER-INFRASTRUCTURE/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/
│   ├── DEPLOYMENT-GUIDE.md
│   ├── INFRASTRUCTURE-OVERVIEW.md
│   ├── MONITORING-DASHBOARD.md
│   ├── MONITORING-AND-MAINTENANCE.md
│   ├── NETWORK-ARCHITECTURE.md
│   └── SECURITY-BASELINE.md
├── monitoring/
│   ├── README.md
│   └── dashboard.html
├── scripts/
│   ├── monitoring-dashboard.py
│   ├── docs-check.py
│   └── http-check.sh
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
├── index.html
└── .gitignore
```

## 🚀 Project Website
The public-facing POWERCORE project page is published through GitHub Pages:

Open POWERCORE Website

The website presents the public server profile and infrastructure overview. Technical documentation remains available in the docs/ directory.
## 🛡️ Public Repository Security Notice
Never publish:
- Administrator source IP allowlists.
- Private IP addresses and confidential internal network maps.
- Router passwords, QR codes, IMEI, or serial numbers.
- SSH private keys or server credentials.
- API secrets and access tokens.
- Unredacted logs or sensitive configuration backups.
## ⚠️ Operational Disclaimer
This repository documents infrastructure and connectivity. It is not a bank-issued confirmation, proof of funds, payment authorization, settlement confirmation, security certification, or independent verification of financial transactions.

All service availability and transaction authorization must be independently verified through the relevant systems and institutions.

## ☕ Support the Project
If this project has helped your research, learning, or security operations, consider supporting its continued development.

<div align="center">

<a href="https://www.paypal.com/paypalme/bungtempong99">
  <img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000" alt="Support Development via PayPal">
</a>

</div>

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

---

<div align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**KONGALI1720 — Engineering Beyond Boundaries**

</div>
