import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_port(process, timeout_s=15):
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java exited with code {process.returncode}")
        try:
            with socket.create_connection(("127.0.0.1", 7000), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError("Server startup timed out")


def _stop(process):
    if process.poll() is not None:
        return
    try:
        process.communicate("stop\n", timeout=5)
    except TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=3)
        except TimeoutExpired:
            process.kill()
            process.wait()


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return
        java = shutil.which("java")
        if not java:
            pytest.fail("JDK 17+ required")
        jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 7000))
        process = Popen(
            [java, "-jar", str(jar)],
            cwd=tmp_path_factory.mktemp("db"),
            stdin=PIPE,
            text=True,
        )
        try:
            _wait_port(process)
            yield
        finally:
            _stop(process)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://127.0.0.1:7000"), None)

    def test_client_register_success(self):
        login = f"loginRegisterCorrect_{uuid4().hex[:12]}"
        account = self.client.register(login, "somePassword")
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.logout(account)

    def test_client_login_success(self):
        login = f"loginCorrectForRelogin_{uuid4().hex[:12]}"
        account = self.client.register(login, "somePassword")
        assert self.client.logout(account)
        account = self.client.login(login, "somePassword")
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.logout(account)

    def test_balance_after_deposit_and_withdraw(self):
        account = self.client.register(f"balance_{uuid4().hex[:12]}", "somePassword")
        assert account is not None
        initial = self.client.get_balance(account)
        assert self.client.deposit(account, 25.5) == initial + 25.5
        assert self.client.withdraw(account, 5.25) == initial + 20.25
        assert self.client.get_balance(account) == initial + 20.25
        assert self.client.logout(account)
