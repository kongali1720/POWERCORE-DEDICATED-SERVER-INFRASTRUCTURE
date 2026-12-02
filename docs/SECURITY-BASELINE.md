# POWERCORE — Security Baseline

## 1. Security Objectives

Establish a documented baseline for secure server administration, network access, and service deployment.

## 2. Current Controls

| Control | Status |
|---|---|
| UFW Firewall | Active |
| Default Incoming Policy | Deny |
| Default Outgoing Policy | Allow |
| SSH TCP Port 22 | Listening |
| SSH Access Test | Successful from authorized source |
| SFTP End-to-End Test | Pending |
| HTTPS Configuration | Pending |

## 3. Administrative Access

- SSH is the current administrative access method.
- Access is restricted by the configured firewall policy.
- Administrative source IP details are not disclosed in this public repository.
- Private keys and credentials must remain outside version control.

## 4. Recommended Operational Practices

- Use SSH key authentication where practical.
- Disable password-based SSH authentication only after key access is verified.
- Keep the operating system and installed packages updated.
- Review firewall rules before changing remote access settings.
- Maintain secure backups of important configuration.
- Monitor authentication logs and unexpected access attempts.
- Apply least-privilege access to users and services.

## 5. Secrets Management

Never commit the following:

- Passwords
- SSH private keys
- API tokens
- Environment files containing secrets
- Router credentials
- Private network configuration
- Personal or administrative access identifiers

## 6. Verification Principle

A control must only be marked operational after it has been tested and its result recorded.

Planned services must not be represented as deployed or production-ready.

## 7. Disclaimer

This document describes infrastructure security practices. It is not a certification, independent security audit, financial guarantee, bank confirmation, or proof of funds.
