"""Run the same stages locally and in GitHub Actions."""
import os
import subprocess
import sys
from pathlib import Path

STAGES = ("build", "test", "analysis", "gate", "deploy")


def python(*args, **kwargs):
    subprocess.run([sys.executable, *args], check=True, **kwargs)


def run(stage):
    reports = Path("reports")
    reports.mkdir(exist_ok=True)
    if stage == "build":
        python("-m", "pip", "wheel", "--no-deps", "--no-build-isolation",
               "--wheel-dir", "dist", ".")
    elif stage == "test":
        python("-m", "pytest", "-q", "--junitxml=reports/junit.xml",
               "--cov=order", "--cov-branch", "--cov-report=term-missing",
               "--cov-report=xml:reports/coverage.xml",
               "--cov-report=html:reports/htmlcov")
    elif stage == "analysis":
        python("-m", "ruff", "check", ".")
    elif stage == "gate":
        python("-m", "coverage", "report", "--fail-under=90")
    elif stage == "deploy":
        wheel = Path("dist/lab14_order-0.1.0-py3-none-any.whl").resolve()
        staging = Path("staging").resolve()
        python("-m", "pip", "install", "--no-deps", "--upgrade",
               "--target", str(staging), str(wheel))
        env = {**os.environ, "PYTHONPATH": str(staging)}
        python("-P", "-c", "from order import total; assert total(100, 2, 10) == 180; "
               "print('Staging smoke test passed')", cwd=staging, env=env)


if __name__ == "__main__":
    stages = sys.argv[1:] or STAGES
    if any(stage not in STAGES for stage in stages):
        sys.exit(f"Valid stages: {', '.join(STAGES)}")
    try:
        for stage in stages:
            print(f"=== {stage} ===", flush=True)
            run(stage)
    except subprocess.CalledProcessError as error:
        print(f"{stage} failed (exit {error.returncode})", file=sys.stderr)
        sys.exit(error.returncode)
