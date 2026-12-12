"""Run the required checks in order and retain their actual output and status."""

import argparse
import ast
from datetime import datetime, timezone
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports" / "latest"
ORDER = (
    "black",
    "flake8",
    "complexity",
    "pyrefly",
    "vulture",
    "bandit",
    "pytest",
    "tests-audit",
)
COMMANDS = {
    "black": [
        "black",
        "--check",
        "--diff",
        "src",
        "tests",
        "scripts",
        "vulture_whitelist.py",
    ],
    "flake8": ["flake8", "src", "--extend-ignore=CCR001"],
    "complexity": ["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"],
    "pyrefly": ["pyrefly", "check", "--python-interpreter-path", sys.executable],
    "vulture": ["vulture", "src", "vulture_whitelist.py"],
    "bandit": ["bandit", "-r", "src"],
    "pytest": ["pytest", "-q"],
}
PACKAGES = (
    "pytest",
    "requests",
    "javaobj-py3",
    "black",
    "flake8",
    "flake8-cognitive-complexity",
    "cognitive-complexity",
    "pyrefly",
    "types-requests",
    "vulture",
    "bandit",
)
SYNTHETIC_PASSWORDS = {
    "Possible hardcoded password: 'somePassword'",
    "Possible hardcoded password: 'wrongPassword'",
    "Possible hardcoded password: 'credential'",
}


def write_report(state):
    lines = [
        "# Фактический отчёт",
        "",
        f"Запуск {state['started_at']}. Python {state['python']}, {state['platform']}.",
        "",
        f"Commit `{state['commit']}`. SHA-256 исходников и конфигураций `{state['source_sha256']}`.",
        "",
        "| Проверка | Код возврата |",
        "|---|---|",
    ]
    lines.extend(
        f"| {item['name']} | {item['exit_code']} |" for item in state["results"]
    )
    lines.extend(
        ["", "## Версии инструментов", "", "```text", state["packages"], "```", ""]
    )
    for item in state["results"]:
        lines.extend(
            [
                f"## {item['name']}",
                "",
                f"`{item['command']}`",
                "",
                f"Код возврата `{item['exit_code']}`.",
                "",
                "````text",
                (REPORTS / item["log"]).read_text(encoding="utf-8"),
                "````",
                "",
            ]
        )
    (REPORTS / "report.md").write_text("\n".join(lines), encoding="utf-8")
    (REPORTS / "results.json").write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def initialize():
    REPORTS.mkdir(parents=True, exist_ok=True)
    generated = [
        "report.md",
        "results.json",
        "vulture-tests.txt",
        "vulture-tests-isolated.txt",
        "bandit-tests-console.txt",
        "bandit-tests.json",
        *(name + ".txt" for name in ORDER),
    ]
    for filename in generated:
        (REPORTS / filename).unlink(missing_ok=True)
    digest = hashlib.sha256()
    paths = sorted(
        list(ROOT.glob("src/**/*.py"))
        + list(ROOT.glob("tests/**/*.py"))
        + list(ROOT.glob("scripts/**/*.py"))
        + [
            ROOT / name
            for name in (
                ".flake8",
                "pytest.ini",
                "pyrefly.toml",
                "requirements.txt",
                "requirements-dev.txt",
                "vulture_whitelist.py",
                ".github/workflows/static-analysis.yml",
            )
        ]
    )
    for path in paths:
        digest.update(path.relative_to(ROOT).as_posix().encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
    state = {
        "started_at": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "commit": os.getenv("GITHUB_SHA", "local working tree"),
        "source_sha256": digest.hexdigest(),
        "packages": "\n".join(f"{name}=={version(name)}" for name in PACKAGES),
        "results": [],
    }
    write_report(state)


def capture(arguments, filename):
    result = subprocess.run(
        [sys.executable, "-m", *arguments],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    (REPORTS / filename).write_text(result.stdout, encoding="utf-8")
    print(result.stdout, end="", flush=True)
    return result


def audit_tests():
    log = []
    dead_code = capture(
        ["vulture", "src", "tests", "vulture_whitelist.py"], "vulture-tests.txt"
    )
    log.extend(
        [
            "vulture src tests vulture_whitelist.py",
            f"exit={dead_code.returncode}",
            dead_code.stdout,
        ]
    )
    if dead_code.returncode:
        return dead_code.returncode, "\n".join(log)
    isolated = capture(["vulture", "tests"], "vulture-tests-isolated.txt")
    log.extend(
        [
            "vulture tests (полный изолированный вывод)",
            f"exit={isolated.returncode}",
            isolated.stdout,
        ]
    )
    if isolated.returncode not in (0, 3):
        return isolated.returncode, "\n".join(log)
    security = capture(
        [
            "bandit",
            "-r",
            "tests",
            "-f",
            "json",
            "-o",
            "reports/latest/bandit-tests.json",
        ],
        "bandit-tests-console.txt",
    )
    log.extend(
        [
            "bandit -r tests -f json (полный вывод)",
            f"exit={security.returncode}",
            security.stdout,
        ]
    )
    if security.returncode not in (0, 1):
        return security.returncode, "\n".join(log) + security.stdout
    document = json.loads((REPORTS / "bandit-tests.json").read_text(encoding="utf-8"))
    if document["errors"]:
        return 2, "\n".join(log) + "\nBandit could not parse every test file."
    reasons = {
        "B101": "pytest использует assert для проверки ожидаемого результата",
        "B105": "синтетическое значение somePassword, wrongPassword или credential",
    }
    accepted = []
    unexpected = []
    for finding in document["results"]:
        path = ROOT / finding["filename"]
        assertions = {
            node.lineno
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
            if isinstance(node, ast.Assert)
        }
        is_assertion = (
            finding["test_id"] == "B101" and finding["line_number"] in assertions
        )
        is_fixture_value = (
            finding["test_id"] == "B105"
            and finding["issue_text"] in SYNTHETIC_PASSWORDS
        )
        if is_assertion or is_fixture_value:
            accepted.append(
                f"{finding['filename']}:{finding['line_number']} {finding['test_id']} — "
                + reasons[finding["test_id"]]
            )
        else:
            unexpected.append(finding)
    log.extend(
        [
            f"Разобрано замечаний {len(document['results'])}. Обоснованных {len(accepted)}.",
            *accepted,
            f"Неожиданных замечаний {len(unexpected)}.",
        ]
    )
    if unexpected:
        log.append(json.dumps(unexpected, ensure_ascii=False, indent=2))
        return 1, "\n".join(log)
    return 0, "\n".join(log)


def execute(name):
    state = json.loads((REPORTS / "results.json").read_text(encoding="utf-8"))
    completed = [item["name"] for item in state["results"]]
    if completed != list(ORDER[: ORDER.index(name)]):
        raise SystemExit("Checks must execute exactly once in the declared order")
    if any(item["exit_code"] for item in state["results"]):
        raise SystemExit("A preceding check failed")
    filename = name + ".txt"
    if name == "tests-audit":
        exit_code, output = audit_tests()
        (REPORTS / filename).write_text(output, encoding="utf-8")
        command = "python scripts/checks.py tests-audit"
    else:
        result = capture(COMMANDS[name], filename)
        exit_code = result.returncode
        command = "python -m " + shlex.join(COMMANDS[name])
    state["results"].append(
        {
            "name": name,
            "command": command,
            "exit_code": exit_code,
            "log": filename,
        }
    )
    write_report(state)
    return exit_code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("init", "all", *ORDER))
    step = parser.parse_args().step
    if step in ("init", "all"):
        initialize()
    if step == "all":
        for name in ORDER:
            status = execute(name)
            if status:
                return status
        return 0
    if step == "init":
        return 0
    return execute(step)


if __name__ == "__main__":
    raise SystemExit(main())
