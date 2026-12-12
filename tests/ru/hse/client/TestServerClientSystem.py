import os
import shutil
import time
import socket

# This fixture uses subprocess solely to start the supplied Java test server.
import subprocess  # nosec B404
import tempfile
import pytest
import requests
from pathlib import Path
from uuid import uuid4

from ru.hse.client.Client import Client


def _wait_server(process, host: str, port: int, timeout_s: float = 12.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")
        try:
            with requests.get(f"http://{host}:{port}/", timeout=0.3) as response:
                if response.status_code == 200 and response.text.startswith(
                    "Server is online."
                ):
                    return
        except requests.RequestException:
            time.sleep(0.1)
            continue
        time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout_s}s")


def _stop_server(process) -> None:
    try:
        process.communicate("stop\n", timeout=5)
    except subprocess.TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=3)


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"
        java_home = os.getenv("JAVA_HOME")
        java = (
            str(Path(java_home) / "bin" / "java") if java_home else shutil.which("java")
        )
        if java is None or not Path(java).is_file():
            raise RuntimeError(
                "Java 17 or newer is required for the supplied test server"
            )

        # A listener from another process must not satisfy this fixture's readiness check.
        with socket.socket() as available_port:
            available_port.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            available_port.bind(("127.0.0.1", 7000))

        with tempfile.TemporaryDirectory() as log_dir:
            log_path = Path(log_dir) / "java-server.log"
            with log_path.open("w", encoding="utf-8") as server_log:
                # The executable is resolved above, and all arguments are trusted paths.
                process = subprocess.Popen(  # nosec B603
                    [str(Path(java).resolve()), "-jar", str(jar_path)],
                    cwd=str(server_dir),
                    stdin=subprocess.PIPE,
                    stdout=server_log,
                    stderr=subprocess.STDOUT,
                    text=True,
                )
                try:
                    _wait_server(process, "127.0.0.1", 7000)
                    yield "local-server"
                except RuntimeError as error:
                    server_log.flush()
                    output = log_path.read_text(encoding="utf-8")
                    raise RuntimeError(
                        f"{error}\nJava server output\n{output}"
                    ) from error
                finally:
                    _stop_server(process)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex[:20]
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex[:20]
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_deposit_withdraw_balance_success(self):
        account = self.client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None
        try:
            assert self.client.deposit(account, 125.5) == 125.5
            assert self.client.withdraw(account, 25.25) == 100.25
            assert self.client.get_balance(account) == 100.25
        finally:
            self.client.logout(account)
