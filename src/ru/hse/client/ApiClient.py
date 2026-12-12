import ipaddress
import platform
import re
import shutil

# ICMP ping uses an argument list without a shell.
import subprocess  # nosec B404

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str, timeout: float = 10.0):
        if timeout <= 0:
            raise ValueError("timeout must be positive")
        self.connection_uri = url.rstrip("/")
        self.timeout = timeout

    def _post(
        self, endpoint: str, body: dict[str, str | int | float]
    ) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{endpoint}",
                json=body,
                headers={"Content-Type": "application/json"},
                timeout=self.timeout,
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except (requests.ConnectionError, requests.Timeout) as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except Exception as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw",
            {"login": login, "session": session, "amount": balance},
        )

    def deposit(
        self,
        login: str,
        session: int,
        balance: float | None = None,
        *,
        amount: float | None = None,
    ) -> OperationResponse:
        if balance is None:
            if amount is None:
                raise TypeError("deposit requires a balance or amount")
            balance = amount
        elif amount is not None:
            raise TypeError("deposit accepts only one of balance and amount")
        return self._post(
            "/account/deposit",
            {"login": login, "session": session, "amount": balance},
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    @staticmethod
    def _ping_command(host: str, count: int) -> list[str]:
        try:
            ipaddress.ip_address(host)
        except ValueError:
            name = host.removesuffix(".")
            if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?", name):
                raise ValueError("Invalid host") from None
        executable = shutil.which("ping")
        if executable is None:
            raise FileNotFoundError("ping executable is unavailable")
        count_option = "-n" if platform.system() == "Windows" else "-c"
        return [executable, count_option, str(count), host]

    def ping_server(self, host: str) -> subprocess.Popen:
        # Validated host, absolute executable and shell=False prevent injection.
        command = self._ping_command(host, 1)
        return subprocess.Popen(command)  # nosec B603

    def ping(self, host: str, retry_count: int) -> bool:
        if retry_count < 1:
            return False
        try:
            # Same validated command as ping_server, bounded by a timeout.
            result = subprocess.run(  # nosec B603
                self._ping_command(host, retry_count),
                timeout=5.0 * retry_count,
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return result.returncode == 0
        except (OSError, ValueError, subprocess.TimeoutExpired):
            return False
