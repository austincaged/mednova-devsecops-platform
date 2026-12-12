
# MedNova - Local Kubernetes Infrastructure

## Overview

The MedNova API was deployed to a local multi-node
Kubernetes cluster using kind to validate application
orchestration, security, scalability and resilience
before deployment to Azure Kubernetes Service (AKS).

## Architecture

- One control plane node
- Two worker nodes
- Dedicated MedNova namespace
- Two application replicas
- Internal ClusterIP Service
- Kubernetes DNS service discovery
- Hardened Docker image: mednova-api:1.0.2

## Configuration Management

- ConfigMap-based environment configuration
- Kubernetes Secret injection
- Separation of application code and configuration
- No plaintext credentials committed to GitHub

## Security Controls

- Non-root execution using UID and GID 10001
- Read-only root filesystem
- Restricted privilege escalation
- All Linux capabilities dropped
- RuntimeDefault seccomp profile
- Disabled service account token automounting
- Dedicated writable temporary storage

## Resource Management

Per application container:

- CPU request: 100m
- CPU limit: 500m
- Memory request: 128Mi
- Memory limit: 256Mi

## Application Resilience

- Startup, liveness and readiness probes
- Topology spread constraints
- Horizontal scaling
- Automatic pod replacement
- Rolling update strategy
- Deployment rollback

## Validation Results

| Test | Result |
|---|---|
| Internal DNS resolution | Passed |
| Service connectivity | Passed |
| ConfigMap injection | Passed |
| Secret injection | Passed |
| Health probe configuration | Passed |
| Non-root execution | Passed |
| Read-only filesystem | Passed |
| Resource configuration | Passed |
| Scaling from 2 to 4 replicas | Passed |
| Automatic pod replacement | Passed |
| Failed image deployment handling | Passed |
| Deployment rollback | Passed |

## Infrastructure Troubleshooting

Initial cluster creation failed because the WSL
environment used cgroup v1.

The issue was resolved by updating WSL and enabling
a compatible cgroup v2 environment.

## Limitations

- Local nodes share a single physical host.
- Secret injection uses a demonstration credential.
- Health endpoints perform basic application checks.
- Resource limits have not been load tested.
- Uninterrupted availability has not been measured.
- Production cloud security controls will be
  implemented during the Azure deployment phase.

## Next Phase

Provision Azure infrastructure using Terraform
and deploy the application to Azure Kubernetes
Service.

