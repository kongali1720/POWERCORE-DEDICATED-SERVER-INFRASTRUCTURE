<div align="center">

# ⚡ POWERCORE
## DEPLOYMENT & OPERATIONAL GUIDE

**Dedicated Server Infrastructure | Deployment Procedures | Service Verification**

![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04.5-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Security](https://img.shields.io/badge/Security-First-198754?style=for-the-badge)
![Infrastructure](https://img.shields.io/badge/Infrastructure-POWERCORE-00D26A?style=for-the-badge)
![Documentation](https://img.shields.io/badge/Documentation-Operational-blue?style=for-the-badge)

*Controlled Deployment. Verified Services. Secure Operations.*

</div>

---

## 01. Purpose & Scope

This guide establishes the operational procedures for inspecting, deploying, validating, and maintaining services within the POWERCORE dedicated server infrastructure.

It provides a standardized reference for:

- Server administration.
- Secure remote access.
- Firewall management.
- Service deployment.
- SFTP verification.
- Application infrastructure preparation.
- Operational monitoring.
- Configuration management and rollback.

This document distinguishes verified infrastructure from planned deployments and pending verification activities.

**Important:** Documented deployment procedures do not imply that planned services have already been installed, activated, or validated.

---

## 02. Current Infrastructure Baseline

### Server Specifications

| Component | Verified Information |
|:---|:---|
| Platform | Dedicated VPS |
| Operating System | Ubuntu 22.04.5 LTS |
| Virtualization | KVM |
| Architecture | x86-64 |
| CPU | 1 vCPU |
| Memory | 2 GB RAM |
| Storage | 40 GB |
| SSH | TCP Port 22 |
| Firewall | UFW |
| Incoming Policy | Default Deny |
| Outgoing Policy | Default Allow |

### Service Readiness Matrix

| Service | Current Status |
|:---|:---|
| Ubuntu Server | INSTALLED |
| SSH | OPERATIONAL |
| UFW Firewall | ACTIVE |
| SFTP | PENDING VERIFICATION |
| Nginx | NOT DEPLOYED |
| FastAPI | NOT DEPLOYED |
| HTTPS | NOT DEPLOYED |
| Monitoring | PLANNED |

---

## 03. Pre-Deployment Requirements

Before initiating any infrastructure deployment:

1. Confirm authorized administrative access.
2. Confirm SSH connectivity.
3. Review available CPU, memory, and storage.
4. Inspect active firewall policies.
5. Identify service requirements and network ports.
6. Review application dependencies.
7. Define authentication and authorization requirements.
8. Prepare a configuration backup.
9. Establish a rollback procedure.
10. Document the deployment objective.

### Initial System Inspection

Run the following commands from an authorized SSH session:

```bash
echo "===== SYSTEM INFORMATION ====="
hostnamectl

echo ""
echo "===== OPERATING SYSTEM ====="
cat /etc/os-release

echo ""
echo "===== CPU INFORMATION ====="
lscpu

echo ""
echo "===== MEMORY ====="
free -h

echo ""
echo "===== STORAGE ====="
df -h

echo ""
echo "===== NETWORK INTERFACES ====="
ip -br addr

echo ""
echo "===== LISTENING SERVICES ====="
sudo ss -tulpn
```

These commands inspect the server and do not install or activate additional services.

---

## 04. SSH Administration

**Status: OPERATIONAL**

SSH is the current administrative access method for the POWERCORE server.

### Operational Requirements

- Preserve an active authorized SSH session during configuration changes.
- Verify a second SSH login before closing the original session.
- Keep private keys outside the repository.
- Never publish passwords or authentication credentials.
- Review firewall rules before changing SSH access.
- Do not disable password authentication until key-based access has been independently verified.
- Maintain authorized administrative access.

### SSH Verification

```bash
echo "===== SSH SERVICE STATUS ====="
systemctl is-active ssh

echo ""
echo "===== SSH LISTENING PORT ====="
sudo ss -lntp | grep ':22'

echo ""
echo "===== SSH SERVICE CONFIGURATION ====="
sudo sshd -t
```

**Expected result:**

- SSH service reports `active`.
- TCP port 22 is listening.
- SSH configuration validation completes without errors.

---

## 05. Firewall Management

**Status: ACTIVE**

UFW currently provides host-level firewall protection.

### Documented Firewall Baseline

| Policy | Configuration |
|:---|:---|
| Incoming Traffic | Deny by Default |
| Outgoing Traffic | Allow by Default |
| SSH | TCP Port 22 |
| Administrative Source Restrictions | Privately Maintained |

### Firewall Inspection

```bash
echo "===== UFW STATUS ====="
sudo ufw status verbose

echo ""
echo "===== NUMBERED FIREWALL RULES ====="
sudo ufw status numbered
```

### Firewall Change Control

Before modifying firewall rules:

1. Confirm the service and required port.
2. Confirm the authorized source network.
3. Preserve administrative SSH access.
4. Review the proposed rule.
5. Apply changes through an authorized session.
6. Verify connectivity and firewall status.
7. Record the change and test result.

**Security requirement:** Do not apply broad inbound access rules without a documented operational requirement.

---

## 06. SFTP Deployment & Verification

<badge color="warning">PENDING END-TO-END VERIFICATION</badge>

SFTP verification must establish that secure file transfer works correctly through the SSH subsystem.

### Verification Requirements

- SSH-based authentication.
- Authorized user access.
- Directory and file permissions.
- Successful file upload.
- Successful file download.
- Rejection of unauthorized access.
- Appropriate operational logging.

### Verification Checklist

- [ ] Confirm SSH service availability.
- [ ] Confirm SFTP subsystem configuration.
- [ ] Confirm authorized account and directory permissions.
- [ ] Test connection from an authorized client.
- [ ] Upload a non-sensitive test file.
- [ ] Download and compare the test file.
- [ ] Verify unauthorized access is rejected.
- [ ] Review relevant authentication logs.
- [ ] Record test date and result.

### Basic SFTP Inspection

```bash
echo "===== SFTP CONFIGURATION ====="
sudo sshd -T | grep -i subsystem

echo ""
echo "===== SSH SERVICE STATUS ====="
systemctl is-active ssh

echo ""
echo "===== AUTHENTICATION LOGS ====="
sudo journalctl -u ssh --no-pager -n 30
```

SFTP must not be marked operational until the complete end-to-end verification procedure passes.

---

## 07. Nginx Deployment

<badge color="info">PLANNED — NOT DEPLOYED</badge>

Nginx is planned as the future reverse proxy and web traffic management component.

### Deployment Prerequisites

1. Define the intended hostname and application purpose.
2. Confirm available memory and storage.
3. Define required listening interfaces and ports.
4. Review UFW exposure requirements.
5. Prepare configuration backups.
6. Establish a rollback procedure.
7. Install only from trusted package repositories.
8. Validate configuration before enabling the service.
9. Perform connectivity and security tests.

### Pre-Deployment Inspection

```bash
echo "===== NGINX INSTALLATION STATUS ====="
if command -v nginx >/dev/null 2>&1; then
    nginx -v
else
    echo "Nginx is not installed."
fi

echo ""
echo "===== PORT 80 AND 443 INSPECTION ====="
sudo ss -lntp | grep -E ':(80|443)\b' || \
echo "No listeners detected on TCP ports 80 or 443."
```

### Deployment Verification Checklist

- [ ] Nginx installation completed.
- [ ] Configuration syntax validated.
- [ ] Required listening ports confirmed.
- [ ] Firewall policies reviewed.
- [ ] Reverse proxy configuration tested.
- [ ] Application connectivity verified.
- [ ] Service logs reviewed.
- [ ] Rollback procedure documented.

No deployment or operational status should be claimed before these checks are completed.

---

## 08. FastAPI Application Infrastructure

<badge color="info">PLANNED — NOT DEPLOYED</badge>

FastAPI is planned as the application API infrastructure.

### Architecture Objectives

- Provide structured API endpoints.
- Support authenticated application access.
- Separate application logic from infrastructure management.
- Enable future integration with other POWERCORE services.
- Support secure communication through a properly configured reverse proxy.

### Deployment Requirements

1. Define application architecture.
2. Identify runtime and dependency requirements.
3. Establish a dedicated application directory.
4. Configure Python virtual environments.
5. Define service execution and restart policies.
6. Configure authentication and authorization.
7. Define API logging and error handling.
8. Validate network exposure.
9. Perform application security testing.

### Python Environment Inspection

```bash
echo "===== PYTHON VERSION ====="
python3 --version

echo ""
echo "===== PIP VERSION ====="
python3 -m pip --version

echo ""
echo "===== AVAILABLE DISK SPACE ====="
df -h /
```

Application deployment remains pending until installation, configuration, and functional verification are complete.

---

## 09. HTTPS & TLS Security

<badge color="info">PLANNED — NOT DEPLOYED</badge>

HTTPS is planned to provide encrypted communication between authorized clients and future web applications.

### Security Requirements

- Valid TLS certificate.
- Correct hostname configuration.
- Certificate renewal procedures.
- Secure TLS configuration.
- Certificate expiration monitoring.
- Redirect from HTTP to HTTPS where appropriate.
- Verification of the complete certificate chain.

### Verification Checklist

- [ ] Domain and DNS configuration confirmed.
- [ ] TLS certificate obtained.
- [ ] Certificate chain validated.
- [ ] HTTPS endpoint tested.
- [ ] HTTP redirect verified where applicable.
- [ ] Certificate renewal procedure documented.
- [ ] External connectivity tested.

HTTPS must not be represented as operational until the endpoint has been deployed and independently tested.

---

## 10. Monitoring & Operational Maintenance

<badge color="info">PLANNED</badge>

Infrastructure monitoring is intended to provide operational visibility and early identification of service issues.

### Recommended Monitoring Areas

| Monitoring Area | Operational Objective |
|:---|:---|
| CPU Utilization | Detect excessive processing load |
| Memory Usage | Identify memory pressure |
| Storage | Monitor available disk capacity |
| Network | Observe connectivity and traffic |
| SSH Logs | Review authentication events |
| Firewall | Review network access events |
| Service Health | Verify service availability |
| System Updates | Maintain security patches |

### Basic System Health Inspection

```bash
echo "===== SYSTEM UPTIME ====="
uptime

echo ""
echo "===== MEMORY USAGE ====="
free -h

echo ""
echo "===== STORAGE USAGE ====="
df -h

echo ""
echo "===== SYSTEM LOAD ====="
cat /proc/loadavg

echo ""
echo "===== FAILED SYSTEMD SERVICES ====="
systemctl --failed
```

Automated monitoring and alerting must remain classified as planned until successfully deployed and tested.

---

## 11. Backup & Recovery Procedures

Infrastructure configuration and operational data should be protected through an appropriate backup strategy.

### Backup Principles

1. Identify critical configuration files.
2. Maintain secure backup storage.
3. Protect backup access with appropriate permissions.
4. Keep credentials outside public repositories.
5. Establish backup retention policies.
6. Test restoration procedures.
7. Document recovery objectives.

### Recovery Verification

- [ ] Backup integrity checked.
- [ ] Restoration procedure documented.
- [ ] Test restoration performed.
- [ ] File permissions verified.
- [ ] Service configuration validated.
- [ ] Recovery result recorded.

A backup must not be considered reliable solely because a backup process reports successful completion. Restoration must also be tested.

---

## 12. Operational Change Management

Every significant infrastructure modification must be documented.

| Field | Description |
|:---|:---|
| Change ID | Unique change reference |
| Change Date | Date of modification |
| Component | Affected infrastructure component |
| Change Description | Summary of the change |
| Administrator | Authorized responsible operator |
| Verification Method | Inspection or test performed |
| Result | Successful, failed, or pending |
| Rollback | Recovery procedure |
| Documentation | Updated technical reference |

### Change Management Principles

- Make changes through authorized access.
- Avoid undocumented configuration modifications.
- Validate before and after deployment.
- Maintain rollback capability.
- Record unexpected failures.
- Update the architecture documentation.

---

## 13. Infrastructure Development Roadmap

| Phase | Scope | Status |
|:---|:---|:---|
| Phase 1 | Server identification and baseline | COMPLETED |
| Phase 2 | Network architecture documentation | IN PROGRESS |
| Phase 3 | SSH and firewall security review | BASELINE DOCUMENTED |
| Phase 4 | SFTP end-to-end verification | PENDING |
| Phase 5 | Nginx deployment | PLANNED |
| Phase 6 | HTTPS and TLS configuration | PLANNED |
| Phase 7 | FastAPI application infrastructure | PLANNED |
| Phase 8 | Monitoring and operational automation | PLANNED |
| Phase 9 | Backup and recovery validation | PLANNED |

---

## 14. Operational Security Disclaimer

This document describes infrastructure administration, deployment procedures, network architecture, and technical service verification.

It does not constitute:

- An independent security audit.
- A security certification.
- A penetration testing report.
- A financial guarantee.
- Proof of funds.
- Bank-issued confirmation.
- Payment authorization.
- Settlement confirmation.

All operational statements must be supported by actual system inspection, deployment records, or documented test results.

Unverified configurations must remain classified as pending verification.

---

<div align="center">

# POWERCORE

**SECURE INFRASTRUCTURE. CONTROLLED DEPLOYMENT. VERIFIED OPERATIONS.**

Dedicated Server Infrastructure  
Network Engineering | System Administration | Infrastructure Security

*Documentation maintained through verified operational records.*

</div>
