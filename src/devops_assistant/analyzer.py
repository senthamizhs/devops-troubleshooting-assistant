"""Read-only rule-based analysis for common DevOps log signatures."""
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Finding:
    title: str
    severity: str
    evidence: str
    explanation: str
    checks: tuple[str, ...]


RULES = {
    "jenkins": [
        ("No space left on device", "Agent disk exhausted", "HIGH",
         "The Jenkins agent or its workspace has run out of disk space.",
         ("Check filesystem usage on the agent.", "Inspect workspace and Docker image/cache usage.", "Clean only approved disposable files.")),
        ("permission denied", "Permission denied", "HIGH",
         "The pipeline process cannot access a file, directory, or executable.",
         ("Check the failing path and file ownership.", "Review agent service permissions.", "Use least-privilege permissions; avoid broad chmod 777 fixes.")),
        ("script returned exit code", "Pipeline command failed", "MEDIUM",
         "A shell or batch command returned a non-zero exit code.",
         ("Inspect the command output immediately before this line.", "Re-run the failing command in a safe non-production environment.", "Check environment variables and dependency versions.")),
        ("Could not resolve host", "DNS or network resolution failure", "HIGH",
         "The agent could not resolve a hostname used by the build.",
         ("Check DNS configuration from the agent.", "Verify proxy and network policies.", "Confirm the hostname is correct and reachable.")),
        ("401 Unauthorized", "Registry or service authentication failed", "HIGH",
         "A remote service rejected the supplied credentials.",
         ("Verify the credential binding and its scope.", "Check token expiry and service permissions.", "Never print secrets into build logs.")),
        ("Tests failed", "Automated tests failed", "MEDIUM",
         "The test stage reports one or more failing tests.",
         ("Identify the first failing test and assertion.", "Compare dependencies and test data with the last passing build.", "Preserve the test report as a CI artifact.")),
    ],
    "kubernetes": [
        ("ImagePullBackOff", "Image pull failure", "HIGH",
         "Kubernetes cannot retrieve the requested container image.",
         ("Verify the image name and tag exist in the registry.", "Check imagePullSecrets and registry permissions.", "Check node connectivity and registry rate limits.")),
        ("ErrImagePull", "Image pull failure", "HIGH",
         "The container image download failed.",
         ("Inspect the detailed event message.", "Verify registry credentials and image reference.", "Check network access from the node.")),
        ("CrashLoopBackOff", "Container repeatedly crashes", "HIGH",
         "The container exits repeatedly and Kubernetes is delaying restarts.",
         ("Inspect previous container logs.", "Check the last termination reason and exit code.", "Review startup configuration, dependencies, and probes.")),
        ("FailedScheduling", "Pod cannot be scheduled", "HIGH",
         "The scheduler could not find a node satisfying the pod's requirements.",
         ("Inspect requested CPU and memory against node capacity.", "Review taints, tolerations, node selectors, and affinity.", "Check pending PVCs and topology constraints.")),
        ("Liveness probe failed", "Liveness probe failure", "HIGH",
         "The kubelet's liveness check is failing and may cause container restarts.",
         ("Verify probe path, port, scheme, and command.", "Check application startup time and initialDelaySeconds.", "Confirm the health endpoint reflects actual application health.")),
        ("FailedMount", "Volume mount failure", "HIGH",
         "Kubernetes could not mount a volume required by the pod.",
         ("Inspect PVC and PV status.", "Check CSI driver health and node events.", "Verify storage class, access mode, and mount permissions.")),
    ],
}


def analyze(text: str, kind: str) -> list[Finding]:
    """Return findings whose signatures occur in text (case-insensitive)."""
    if kind not in RULES:
        raise ValueError("kind must be 'jenkins' or 'kubernetes'")
    lowered = text.lower()
    findings: list[Finding] = []
    for signature, title, severity, explanation, checks in RULES[kind]:
        if signature.lower() in lowered:
            # Preserve the matching source line as evidence, without dumping the full log.
            evidence = next(
                (line.strip() for line in text.splitlines() if signature.lower() in line.lower()),
                signature,
            )
            findings.append(Finding(title, severity, evidence, explanation, checks))
    return findings
