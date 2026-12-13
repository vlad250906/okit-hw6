"""Проверка замечаний Bandit, специфичных для pytest и учебного сервера."""

import json
import subprocess
from collections import Counter
from pathlib import Path


def reviewed(issue: dict) -> bool:
    path = Path(issue["filename"])
    line = path.read_text(encoding="utf-8").splitlines()[issue["line_number"] - 1]
    code = line.partition("#")[0].strip()
    rule = issue["test_id"]
    if rule == "B101":
        return code.startswith("assert ")
    if rule == "B105":
        return code in {
            'correct_password = "somePassword"',
            'incorrect_password = "somePassword"',
            'incorrect_password = "wrongPassword"',
        }
    if path != Path("tests/ru/hse/client/TestServerClientSystem.py"):
        return False
    if rule == "B404":
        return code == "from subprocess import PIPE, Popen, TimeoutExpired"
    if rule == "B603":
        return (
            code == "process = Popen(" and '[java, "-jar", str(jar)],' in issue["code"]
        )
    return False


def main() -> None:
    command = ["bandit", "-r", "tests", "-f", "json"]
    print("$", *command, flush=True)
    scan = subprocess.run(command, stdout=subprocess.PIPE, encoding="utf-8")
    if scan.returncode not in (0, 1):
        scan.check_returncode()
    data = json.loads(scan.stdout)
    issues = data["results"]
    if data["errors"] or scan.returncode != int(bool(issues)):
        raise SystemExit(f"Incomplete scan: {data['errors']}")
    unexpected = []
    for issue in issues:
        ok = reviewed(issue)
        print(
            issue["filename"],
            issue["line_number"],
            issue["test_id"],
            issue["issue_text"],
            "reviewed" if ok else "NEW",
        )
        if not ok:
            unexpected.append(issue)
    print("Bandit tests exit code:", scan.returncode)
    print("By rule:", dict(Counter(i["test_id"] for i in issues)))
    if unexpected:
        raise SystemExit(f"Unreviewed findings: {len(unexpected)}")


if __name__ == "__main__":
    main()
