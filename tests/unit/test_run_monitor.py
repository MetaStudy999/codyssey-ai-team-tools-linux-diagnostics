"""입문자 관제 실행기의 안전한 대상 선택과 실제 연습 로그를 확인한다."""
import csv
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[2]


class RunMonitorTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="b42-monitor-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "repo"
        self.home = self.root / "home"
        self.bin = self.root / "tools"
        self.home.mkdir()
        self.bin.mkdir()
        shutil.copytree(SOURCE / "scripts", self.repo / "scripts")
        shutil.copytree(SOURCE / "src", self.repo / "src")
        self.script = self.repo / "scripts" / "run-monitor.sh"
        self.env = {**os.environ, "HOME": str(self.home), "PATH": f"{self.bin}:{os.environ['PATH']}"}
        self.targets = self.root / "pids"
        self.targets.write_text("")
        self.env["TARGETS"] = str(self.targets)
        self.write_tool("ps", '#!/bin/bash\nif [[ $1 == -u ]]; then cat "$TARGETS"; else exec /usr/bin/ps "$@"; fi\n')

    def write_tool(self, name, content):
        path = self.bin / name
        path.write_text(content)
        path.chmod(0o700)

    def run_cli(self, *args):
        return subprocess.run(["bash", str(self.script), *args], cwd=self.root,
                              env=self.env, capture_output=True, text=True, timeout=20)

    def start_target(self, name):
        # 제공 바이너리가 아닌 일반 sleep 복사본. 프로세스 이름만 검증한다.
        target = self.root / name
        shutil.copyfile(shutil.which("sleep"), target)
        target.chmod(0o700)
        proc = subprocess.Popen([str(target), "30"])
        self.addCleanup(proc.wait)
        self.addCleanup(proc.terminate)
        with self.targets.open("a") as stream:
            stream.write(f"{proc.pid}\n")
        return proc

    def result(self, output):
        line = next(line for line in output.splitlines() if line.startswith("MONITOR_LOG="))
        return Path(line.split("=", 1)[1])

    def test_help_and_invalid_options(self):
        self.assertEqual(self.run_cli("--help").returncode, 0)
        for args in [("--pid", "0"), ("--case", "invalid"), ("--practice", "extra")]:
            self.assertEqual(self.run_cli(*args).returncode, 2)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_no_app_gives_practice_hint(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("--practice", result.stdout)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_wrong_executable_rejected(self):
        proc = self.start_target("not-agent-leak-app-x86")
        result = self.run_cli("--pid", str(proc.pid))
        self.assertEqual(result.returncode, 1)
        self.assertIsNone(proc.poll())
        self.assertEqual(list(self.home.iterdir()), [])

    def test_multiple_apps_require_choice(self):
        first = self.start_target("agent-leak-app-x86")
        second = self.start_target("agent-leak-app-arm64")
        result = self.run_cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"--pid {first.pid}", result.stdout)
        self.assertIn(f"--pid {second.pid}", result.stdout)
        self.assertEqual(list(self.home.iterdir()), [])

    def test_auto_target_uses_existing_monitor(self):
        proc = self.start_target("agent-leak-app-x86")
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        with self.result(result.stdout).open() as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        self.assertEqual(len(rows), 10)
        self.assertTrue(all(row["pid"] == str(proc.pid) for row in rows))
        self.assertIsNone(proc.poll())

    def test_practice_creates_real_log_and_label(self):
        result = self.run_cli("--practice")
        self.assertEqual(result.returncode, 0, result.stderr)
        log = self.result(result.stdout)
        self.assertEqual((log.parent.parent / "practice.txt").read_text(), "PRACTICE_ONLY\n")
        with log.open() as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        self.assertEqual(len(rows), 4)
        self.assertIn("NO_WARNING", result.stdout)
        self.assertIn("RSS(KiB)", result.stdout)

    def test_case_uses_only_existing_safe_launcher_and_analysis(self):
        # 모의 실행기가 안전한 sleep 표본을 남긴다. 실제 장애 앱은 실행하지 않는다.
        (self.repo / "scripts" / "run-app.sh").write_text(
            '#!/bin/bash\nset -e\n[[ $1 == oom-before && $2 == --evidence-root ]]\n'
            'capture="$3/b42-oom-before.fixture/oom-before/pid-samples"\n'
            'mkdir -p "$(dirname "$capture")"\n'
            'sleep 3 & pid=$!\ntrap \'wait "$pid"\' EXIT\n'
            'bash "$(dirname "$0")/diagnostics.sh" collect "$pid" "$capture" 2 1\n'
        )
        result = self.run_cli("--case", "oom-before")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.result(result.stdout).is_file())
        self.assertIn("INSUFFICIENT_SAMPLES", result.stdout)

    def test_failed_case_has_no_fallback(self):
        (self.repo / "scripts" / "run-app.sh").write_text("#!/bin/bash\nexit 7\n")
        result = self.run_cli("--case", "oom-before")
        self.assertEqual(result.returncode, 7)
        self.assertNotIn("MONITOR_LOG=", result.stdout)
        self.assertEqual(list(self.home.glob("**/monitor.log")), [])
