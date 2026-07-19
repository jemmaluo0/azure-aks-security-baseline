import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List

import yaml


def iter_yaml_documents(path: Path):
    with path.open("r", encoding="utf-8") as f:
        for doc in yaml.safe_load_all(f):
            if doc:
                yield doc


def audit_manifest(path: Path) -> List[Dict[str, Any]]:
    findings: List[Dict[str, Any]] = []

    for doc in iter_yaml_documents(path):
        kind = doc.get("kind", "")
        metadata = doc.get("metadata", {})
        name = metadata.get("name", "<unnamed>")

        if kind in {"Pod", "Deployment", "StatefulSet", "DaemonSet", "Job", "CronJob"}:
            spec = doc.get("spec", {})
            pod_spec = spec.get("template", {}).get("spec", spec)

            for idx, container in enumerate(pod_spec.get("containers", [])):
                container_name = container.get("name", f"container-{idx}")
                sec_ctx = container.get("securityContext", {}) or {}

                if sec_ctx.get("privileged") is True:
                    findings.append({
                        "severity": "high",
                        "message": f"{kind}/{name} container {container_name} runs privileged=true",
                        "path": str(path),
                    })

                if sec_ctx.get("allowPrivilegeEscalation") is True:
                    findings.append({
                        "severity": "high",
                        "message": f"{kind}/{name} container {container_name} allows privilege escalation",
                        "path": str(path),
                    })

                if pod_spec.get("hostNetwork") is True:
                    findings.append({
                        "severity": "high",
                        "message": f"{kind}/{name} uses hostNetwork=true",
                        "path": str(path),
                    })

                if pod_spec.get("hostPID") is True:
                    findings.append({
                        "severity": "high",
                        "message": f"{kind}/{name} uses hostPID=true",
                        "path": str(path),
                    })

                if pod_spec.get("hostIPC") is True:
                    findings.append({
                        "severity": "high",
                        "message": f"{kind}/{name} uses hostIPC=true",
                        "path": str(path),
                    })

        if kind in {"Role", "ClusterRole"}:
            for rule in doc.get("rules", []):
                verbs = rule.get("verbs", [])
                resources = rule.get("resources", [])
                if "*" in verbs or "*" in resources:
                    findings.append({
                        "severity": "high",
                        "message": f"{kind}/{name} has wildcard verbs/resources",
                        "path": str(path),
                    })

        if kind in {"ClusterRoleBinding", "RoleBinding"}:
            role_ref = doc.get("roleRef", {})
            if role_ref.get("name") == "cluster-admin":
                findings.append({
                    "severity": "high",
                    "message": f"{kind}/{name} binds to cluster-admin",
                    "path": str(path),
                })

    return findings


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--path", default="k8s/base", help="Path to YAML manifests")
    args = parser.parse_args()

    root = Path(args.path)
    files = sorted(root.glob("*.yaml")) if root.exists() else []

    if not files:
        print("No YAML files found.")
        sys.exit(1)

    findings: List[Dict[str, Any]] = []
    for file_path in files:
        findings.extend(audit_manifest(file_path))

    if findings:
        print("Security baseline findings:")
        for finding in findings:
            print(f"- [{finding['severity'].upper()}] {finding['message']} ({finding['path']})")
        sys.exit(1)

    print("No security baseline issues detected.")
    sys.exit(0)


if __name__ == "__main__":
    main()
