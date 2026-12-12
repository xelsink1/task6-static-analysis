"""Names used by pytest, unittest.mock, or external callers.

This file is input to Vulture and is never imported by the application.
Each entry names a specific member, without suppressing a class or directory.
"""

from unittest.mock import Mock

from ru.hse.OperationResponse import OperationResponse
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.client.ApiClient import ApiClient

# unittest.mock consumes these configuration attributes when a mock is called.
Mock.return_value
Mock.side_effect

# pytest discovers and invokes the autouse fixture by its decorated definition.
_.server_for_tests

# These public authorization hooks remain available to external API consumers.
ApiClient.ping
ApiClient.ping_server
IAuthorizationSource.ping

# Keep the original public response singletons available to external callers.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION
