import os
import subprocess
from pathlib import Path

commands = (
    "black --check --diff src tests",
    "flake8 src --extend-ignore=CCR001",
    "flake8 src --select=CCR001 --max-cognitive-complexity=7",
    "pyrefly check",
    "vulture src",
    "bandit -r src",
    "pytest -q --tb=short",
    "vulture tests",
    "bandit -r tests",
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
        print(result.stdout)
        report.write(
            f"## {number}. {command}\n\nКод возврата `{result.returncode}`\n\n"
        )
        report.write(f"````text\n{result.stdout}\n````\n\n")
        report.flush()
        if result.returncode:
            failures.append(command)

if failures:
    raise SystemExit("Failed checks: " + ", ".join(failures))
