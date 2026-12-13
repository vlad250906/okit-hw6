import os
import subprocess
from pathlib import Path

commands = (
    "black --check --diff src tests scripts vulture_whitelist.py",
    "flake8 src --extend-ignore=CCR001",
    "flake8 src --select=CCR001 --max-cognitive-complexity=7",
    "pyrefly check",
    "vulture src vulture_whitelist.py",
    "bandit -r src",
    "pytest -q --tb=short",
    "vulture tests scripts/vulture_tests.py",
    "python scripts/audit_tests.py",
)

failures = []
with Path("checks_report.md").open("w", encoding="utf-8") as report:
    report.write("# Отчёт по автопроверке проекта\n\n")
    report.write(f"Коммит `{os.getenv('GITHUB_SHA', 'local')}`\n\n")
    for number, command in enumerate(commands, 1):
        print(f"$ {command}", flush=True)
        result = subprocess.run(
            command.split(),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
            errors="replace",
            env={**os.environ, "NO_COLOR": "1"},
        )
        output = result.stdout.replace(str(Path.cwd()), ".")
        print(output)
        report.write(
            f"## {number}. {command}\n\nКод возврата `{result.returncode}`\n\n"
        )
        report.write(f"````text\n{output}\n````\n\n")
        report.flush()
        if result.returncode:
            failures.append(command)

if failures:
    raise SystemExit("Failed checks: " + ", ".join(failures))
