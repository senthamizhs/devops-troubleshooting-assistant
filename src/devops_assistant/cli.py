"""Command-line interface."""
import argparse
from pathlib import Path
from .analyzer import analyze


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="devops-assist",
        description="Read-only triage of Jenkins logs or Kubernetes diagnostic text.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("analyze", help="Analyse a local text file")
    cmd.add_argument("file", type=Path)
    cmd.add_argument("--kind", choices=("jenkins", "kubernetes"), required=True)
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error(f"file does not exist: {args.file}")
    content = args.file.read_text(encoding="utf-8", errors="replace")
    findings = analyze(content, args.kind)
    if not findings:
        print("No known signatures found. This does not mean the system is healthy.")
        return
    for item in findings:
        print(f"\n[{item.severity}] {item.title}")
        print(f"Evidence: {item.evidence}")
        print(f"Why it matters: {item.explanation}")
        print("Suggested checks:")
        for check in item.checks:
            print(f"  - {check}")


if __name__ == "__main__":
    main()
