from collections.abc import Callable
from threading import Lock
from typing import TypeVar

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient

_Result = TypeVar("_Result", bool, Account | None)
_COMMON_ERRORS = (
    OperationResponse.NULL_ARGUMENT,
    OperationResponse.UNDEFINED_ERROR,
    OperationResponse.CONNECTION_ERROR,
)


class Client:
    def __init__(
        self,
        auth_source: IAuthorizationSource | str | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if isinstance(auth_source, str):
            if data_source is not None:
                raise ValueError(
                    "A server URL must be used without a separate data source"
                )
            api = ApiClient(auth_source)
            self.account_manager = AccountManager(api, api)
        else:
            self.account_manager = AccountManager(auth_source, data_source)
        self._operation_lock = Lock()

    def get_account_manager(self) -> AccountManager:
        return self.account_manager

    def _run(self, operation: Callable[[], _Result], *error_codes: int) -> _Result:
        manager = self.get_account_manager()
        with self._operation_lock:
            start = len(manager.get_exceptions())
            result = operation()
            if result:
                return result
            for error in manager.get_exceptions()[start:]:
                if error.response.code in (*_COMMON_ERRORS, *error_codes):
                    raise error
                print(error)
            return result

    def register(self, login: str | None, password: str | None) -> Account | None:
        return self._run(
            lambda: self.account_manager.register(login, password),
            OperationResponse.ALREADY_INITIATED,
        )

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._run(
            lambda: self.account_manager.login(login, password),
            OperationResponse.ALREADY_LOGGED,
            OperationResponse.NO_USER_INCORRECT_PASSWORD,
        )

    def logout(self, account: Account | None) -> bool:
        return self._run(
            lambda: self.account_manager.logout(account),
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        )

    @staticmethod
    def _balance_from_response(response: OperationResponse) -> float:
        if response.code == OperationResponse.SUCCEED:
            return response.body
        if response.code == OperationResponse.INCORRECT_RESPONSE:
            print(response)
            return float("nan")
        raise OperationException(response)

    @staticmethod
    def get_balance(account: Account) -> float:
        return Client._balance_from_response(account.get_balance())

    @staticmethod
    def withdraw(account: Account, amount: float) -> float:
        return Client._balance_from_response(account.withdraw(amount))

    @staticmethod
    def deposit(account: Account, amount: float) -> float:
        return Client._balance_from_response(account.deposit(amount))
