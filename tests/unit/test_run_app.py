"""실제 Bash 실행기의 옵션, 안전장치, 결과 판정을 가짜 systemd 단위로 시험한다.

제공 바이너리는 실행하지 않는다. 각 테스트는 임시 저장소와 모의 명령을 사용한다.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import zipfile


SOURCE = Path(__file__).resolve().parents[2] / "scripts" / "run-app.sh"


class RunAppTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="b42-launcher-test-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "repo with space"
        self.bin = self.root / "fake tools"
        self.home = self.root / "home with space"
        self.custom = self.root / "evidence with space"
        self.monitor = self.root / "codyssey-ai-team-tools-linux-monitor" / "bin" / "monitor.sh"
        for directory in (self.repo / "scripts", self.repo / "tests", self.bin, self.home, self.custom, self.monitor.parent):
            directory.mkdir(parents=True, exist_ok=True)
        self.script = self.repo / "scripts" / "run-app.sh"
        shutil.copyfile(SOURCE, self.script)
        self.write_executable(self.monitor, "#!/bin/bash\nexit 91\n")
        self.write_executable(self.repo / "tests" / "diagnostics-live.sh", "#!/bin/bash\nexit 92\n")
        with zipfile.ZipFile(self.repo / "agent-app-leak.zip", "w") as archive:
            archive.writestr("not-a-real-app.txt", "safe fixture only")
        for command in ("bwrap", "ip", "ss"):
            self.write_executable(self.bin / command, "#!/bin/bash\nexit 93\n")
        self.write_executable(self.bin / "stat", "#!/bin/bash\nprintf '%s\\n' \"${TEST_CGROUP_FS:-cgroup2fs}\"\n")
        self.write_executable(self.bin / "systemctl", "#!/bin/bash\nexit \"${TEST_MANAGER_RC:-0}\"\n")
        self.write_executable(self.bin / "systemd-run", '''#!/usr/bin/env python3
import json, os, pathlib, sys
args = sys.argv[1:]
pathlib.Path(os.environ['TEST_ARGS']).write_text(json.dumps(args))
mode = os.environ.get('TEST_MODE', 'boot_ok')
scenario, monitor, capture = args[-3:]
capture = pathlib.Path(capture)
if mode == 'unit_failed':
    print('mock unit failed')
    sys.exit(7)
if mode == 'missing':
    sys.exit(0)
capture.mkdir()
(capture / 'pid-samples').mkdir()
(capture / 'monitor').mkdir()
reason = 'boot_observed' if mode == 'boot_ok' else 'app_exit'
cleanup = 'FAIL' if mode == 'cleanup_failed' else 'PASS'
listener_pid = 'NA' if mode == 'missing_pid' else '18'
(capture / 'conditions.txt').write_text(f'case={scenario}\\ncleanup={cleanup}\\nharness_exit_code=0\\nend_reason={reason}\\nlistener_pid={listener_pid}\\n')
(capture / 'listener.after').write_text('listener remains' if mode == 'listener_remains' else '')
for filename in ('preflight.log', 'console.log', 'listener.during', 'pid-samples/samples.log', 'monitor/monitor.log'):
    (capture / filename).write_text('synthetic fixture, not actual evidence\\n')
print('mock capped unit completed')
''')
        self.args_file = self.root / "unit-args.json"
        self.env = {**os.environ, "HOME": str(self.home), "PATH": f"{self.bin}:{os.environ['PATH']}",
                    "TEST_ARGS": str(self.args_file), "LC_ALL": "C.UTF-8"}

    @staticmethod
    def write_executable(path, contents):
        path.write_text(contents, encoding="utf-8")
        path.chmod(0o700)

    def invoke(self, *args, **env_override):
        # 현재 디렉터리가 저장소의 루트와 다를 때도 작동해야 한다.
        return subprocess.run(["bash", str(self.script), *args], cwd=self.root, env={**self.env, **env_override},
                              capture_output=True, text=True, timeout=10)

    def result_dir(self, output):
        line = next(line for line in output.splitlines() if line.startswith("EVIDENCE_DIR="))
        return Path(line.split("=", 1)[1])

    def test_help_has_no_execution(self):
        result = self.invoke("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("Usage:", result.stdout)
        self.assertFalse(self.args_file.exists())

    def test_invalid_case_and_options_rejected(self):
        for args in [("unsupported",), ("boot", "--monitor"), ("boot", "--unsafe", "x"), ("boot", "--monitor", "a", "--monitor", "b")]:
            with self.subTest(args=args):
                result = self.invoke(*args)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(self.args_file.exists())

    def test_check_does_not_launch_unit(self):
        result = self.invoke("check")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("NOT_VERIFIED: app boot", result.stdout)
        self.assertFalse(self.args_file.exists())
        self.assertEqual(list(self.home.iterdir()), [])

    def test_boot_uses_fixed_caps_and_verified_evidence(self):
        result = self.invoke("boot")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("RESULT=BOOT_OBSERVED", result.stdout)
        run_dir = self.result_dir(result.stdout)
        self.assertEqual(run_dir.parent, self.home)
        args = json.loads(self.args_file.read_text())
        for expected in ("--user", "--wait", "--pipe", "--collect", "--property=CPUQuota=100%", "--property=MemoryMax=768M",
                         "--property=MemorySwapMax=0", "--property=TasksMax=48", "--property=RuntimeMaxSec=90s",
                         "--property=TimeoutStopSec=5s", "--property=KillMode=control-group", "--property=LimitFSIZE=16777216"):
            self.assertIn(expected, args)
        self.assertEqual(args[-5:], ["/bin/bash", str(self.repo / "tests" / "diagnostics-live.sh"), "boot", str(self.monitor), str(run_dir / "boot")])
        self.assertIn("mock capped unit completed", (run_dir / "launcher.log").read_text())
        self.assertIn("launcher_status=BOOT_OBSERVED", (run_dir / "launcher-status.txt").read_text())
        self.assertEqual(run_dir.stat().st_mode & 0o777, 0o700)

    def test_explicit_paths_and_repeat_preserve_evidence(self):
        custom_monitor = self.root / "alternate monitor.sh"
        self.write_executable(custom_monitor, "#!/bin/bash\nexit 91\n")
        first = self.invoke("boot", "--monitor", str(custom_monitor), "--evidence-root", str(self.custom))
        second = self.invoke("boot", "--monitor", str(custom_monitor), "--evidence-root", str(self.custom))
        self.assertEqual([first.returncode, second.returncode], [0, 0], (first.stderr, second.stderr))
        a, b = self.result_dir(first.stdout), self.result_dir(second.stdout)
        self.assertNotEqual(a, b)
        self.assertTrue((a / "launcher-status.txt").is_file())
        self.assertEqual(b.parent, self.custom)
        self.assertEqual(json.loads(self.args_file.read_text())[-2], str(custom_monitor))

    def test_nonboot_capture_not_diagnosis(self):
        result = self.invoke("oom-before", TEST_MODE="app_exit")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("RESULT=CAPTURE_COMPLETE", result.stdout)
        self.assertNotIn("RESULT=BOOT_OBSERVED", result.stdout)
        unverified = self.invoke("oom-before", TEST_MODE="missing_pid")
        self.assertEqual(unverified.returncode, 1)
        self.assertIn("RESULT=CAPTURE_NOT_VERIFIED", unverified.stdout)

    def test_unit_failure_propagates_and_retains_log(self):
        result = self.invoke("boot", TEST_MODE="unit_failed")
        self.assertEqual(result.returncode, 7)
        run_dir = self.result_dir(result.stdout)
        self.assertIn("mock unit failed", (run_dir / "launcher.log").read_text())
        self.assertIn("launcher_status=UNIT_FAILED", (run_dir / "launcher-status.txt").read_text())

    def test_unverified_boot_does_not_pass(self):
        result = self.invoke("boot", TEST_MODE="app_exit")
        self.assertEqual(result.returncode, 1)
        self.assertIn("RESULT=BOOT_NOT_VERIFIED", result.stdout)

    def test_missing_or_invalid_cleanup_evidence_does_not_pass(self):
        for mode in ("missing", "cleanup_failed", "listener_remains"):
            with self.subTest(mode=mode):
                result = self.invoke("boot", TEST_MODE=mode)
                self.assertEqual(result.returncode, 1)
                self.assertIn("RESULT=CAPTURE_NOT_VERIFIED", result.stdout)

    def test_missing_monitor_or_archive_is_blocked(self):
        self.assertEqual(self.invoke("boot", "--monitor", str(self.root / "missing")).returncode, 1)
        (self.repo / "agent-app-leak.zip").unlink()
        self.assertEqual(self.invoke("boot").returncode, 1)
        self.assertFalse(self.args_file.exists())

    def test_invalid_cgroup_or_user_manager_is_blocked(self):
        self.assertEqual(self.invoke("boot", TEST_CGROUP_FS="tmpfs").returncode, 1)
        self.assertEqual(self.invoke("boot", TEST_MANAGER_RC="1").returncode, 1)
        self.assertFalse(self.args_file.exists())
        self.assertEqual(list(self.home.iterdir()), [])

    def test_corrupt_zip_and_repo_output_are_blocked(self):
        self.assertEqual(self.invoke("boot", "--evidence-root", str(self.repo)).returncode, 1)
        (self.repo / "agent-app-leak.zip").write_bytes(b"not a zip")
        self.assertEqual(self.invoke("boot").returncode, 1)
        self.assertFalse(self.args_file.exists())
