# DevOps Troubleshooting Assistant

A small, open-source Python CLI that helps DevOps engineers triage Jenkins build logs and Kubernetes diagnostic text. It identifies common failure signatures, explains why they matter, and suggests safe next checks.

> **Project status:** early development / MVP. It is a diagnostic aid, not an autonomous remediation tool. It does not change clusters, restart workloads, or execute shell commands.

## Features

- Analyse Jenkins console logs for common pipeline, test, Docker, authentication, and network failures.
- Analyse Kubernetes `describe` output and event text for common pod scheduling, image-pull, crash-loop, probe, and PVC issues.
- Print concise findings with severity, evidence, and suggested investigation steps.
- Run locally with Python 3.10+; no cloud credentials or external services required.
- Include unit tests and GitHub Actions CI.

## Quick start

```bash
git clone https://github.com/senthamizhs/devops-troubleshooting-assistant.git
cd ai-devops-troubleshooting-assistant
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Linux/macOS:
# source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Analyse a sample:

```bash
python -m devops_assistant analyze examples/jenkins_failed_build.log --kind jenkins
python -m devops_assistant analyze examples/kubernetes_pod_events.txt --kind kubernetes
```

Run tests:

```bash
pytest
```

## Example output

```text
[HIGH] Image pull failure
Evidence: Failed to pull image "example/api:latest"
Why it matters: The node cannot retrieve the requested container image.
Suggested checks:
  - Verify the image name and tag exist in the registry.
  - Check imagePullSecrets and registry permissions.
  - Check node connectivity and registry rate limits.
```

## Supported signatures (initial set)

| Source | Signature | Initial guidance |
|---|---|---|
| Jenkins | `script returned exit code` | Inspect the preceding command output and failing stage |
| Jenkins | `No space left on device` | Check workspace, agent disk, and Docker storage |
| Jenkins | `permission denied` | Review file ownership and least-privilege agent permissions |
| Kubernetes | `ImagePullBackOff` / `ErrImagePull` | Verify image reference, registry access, and pull secret |
| Kubernetes | `CrashLoopBackOff` | Inspect previous container logs, exit code, and probes |
| Kubernetes | `FailedScheduling` | Inspect requests, node capacity, taints, and affinity |
| Kubernetes | `Liveness probe failed` | Check probe path/port, startup time, and application health |
| Kubernetes | `FailedMount` | Inspect PVC, volume, CSI driver, and mount events |

## Safety and privacy

- Logs may contain secrets, tokens, hostnames, customer data, or internal URLs. Redact sensitive values before sharing logs or opening issues.
- This tool performs read-only text analysis. It never connects to a Kubernetes cluster or Jenkins server.
- Recommendations are starting points. Validate them against your environment and change-management process.
- Do not commit credentials, kubeconfigs, production logs, or customer data.

## Roadmap

- [ ] Add structured JSON output.
- [ ] Add more Jenkins and Kubernetes signatures with regression tests.
- [ ] Add optional LLM explanations behind an explicit opt-in interface.
- [ ] Add anonymisation/redaction helpers for common secret patterns.
- [ ] Add sample fixtures from synthetic, non-production incidents.
- [ ] Publish versioned releases and contribution guidance.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please include tests for new detection rules and use synthetic or properly redacted logs.

## License

MIT. See [LICENSE](LICENSE).
