# Container Security Assessment

## Overview

The MedNova API container image was assessed using Trivy to identify operating system and Python dependency vulnerabilities. Security remediation was performed through iterative container builds, dependency updates and runtime hardening.

## Assessment Tools

- Trivy 0.77.0
- Docker Engine
- Python 3.12
- Bandit
- Pytest

## Remediation Results

| Severity | Baseline (1.0.0) | Patched (1.0.1) | Hardened (1.0.2) |
|---|---:|---:|---:|
| Critical | 0 | 0 | 0 |
| High | 54 | 48 | 47 |
| Medium | 85 | 63 | 62 |
| Low | 90 | 73 | 72 |
| Unknown | 12 | 12 | 12 |
| Total | 241 | 196 | 193 |
| Fixable high and critical | 7 | 1 | 0 |

## Security Controls Implemented

- Lightweight Python base image.
- Operating system security updates.
- OpenSSL and Zstandard vulnerability remediation.
- Python dependency compatibility checks.
- Removal of pip from the runtime filesystem.
- Non-root container execution using UID and GID 10001.
- Restricted Docker build context.
- Automated vulnerability gate using Trivy exit codes.

## Key Achievements

- 19.9% reduction in overall vulnerability findings.
- 100% reduction in reported high and critical findings with available fixes.
- Successful functional regression testing of all four API endpoints.
- No vulnerability suppression rules used.

## Residual Risks

The final image contains 193 reported vulnerability findings, including 47 high-severity findings. No high or critical findings with available fixes were reported at the time of the final scan.

Remaining findings require continued monitoring, exploitability assessment and documented risk review before production deployment.

## Security Gate Policy

The initial automated security gate blocks images containing high or critical vulnerabilities with available fixes.

Additional production deployment controls must include:

- Blocking critical vulnerabilities regardless of patch availability.
- Reviewing unresolved high-severity findings.
- Periodic vulnerability rescanning.
- Regular base image and dependency updates.

## Assessment Evidence

- `trivy-before.json` — Initial vulnerability assessment.
- `trivy-after.json` — Intermediate remediation assessment.
- `trivy-final.json` — Final hardened image assessment.

Final image: `mednova-api:1.0.2`

Assessment date: 6 December 2026.
