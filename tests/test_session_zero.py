from unittest.mock import create_autospec

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager


def test_zero_session_is_accepted_for_registration_and_logout():
    auth = create_autospec(IAuthorizationSource, instance=True)
    auth.register.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    auth.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
    data = create_autospec(IAccountDataSource, instance=True)
    manager = AccountManager(auth, data)

    account = manager.register("user", "credential")
    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account) is True
    auth.logout.assert_called_once_with("user", 0)
    assert manager.get_exceptions() == []
