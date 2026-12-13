from unittest.mock import MagicMock, create_autospec, patch

import pytest
import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


@pytest.mark.parametrize("body", [None, "a|b", "", -123, 2**63 - 1, 123.5])
def test_response_roundtrip(body):
    result = R.from_string(R(R.SUCCEED, body).to_result_string())
    assert result.code == R.SUCCEED
    assert result.body == body
    assert type(result.body) is type(body)


@pytest.mark.parametrize("text", ["", "-1", "3|4|abc", "0|1", "0|2|!!!", "0|2|AA=="])
def test_malformed_response(text):
    result = R.from_string(text)
    assert result.code == R.UNDEFINED_ERROR
    assert result.body == text


def test_nested_exception():
    error = OperationException(R.from_string("4|3|5|1|x|y"))
    assert error.to_result_string() == "4|3|5|1|x|y"
    assert str(error) == "INCORRECT RESPONSE[UNDEFINED ERROR[x|y]]"


def test_api_port_retry():
    api = ApiClient("https://example.test:7443")
    with patch(
        "socket.create_connection", side_effect=[OSError(), MagicMock()]
    ) as dial:
        assert api.ping("example.test", 1)
        assert dial.call_count == 2
        dial.assert_called_with(("example.test", 7443), timeout=2)


def test_api_timeout():
    api = ApiClient("https://example.test/")
    with patch("requests.post", side_effect=requests.Timeout) as post:
        assert api.deposit("test", 4, 2.5).code == R.CONNECTION_ERROR
        post.assert_called_once_with(
            "https://example.test/account/deposit",
            json={"login": "test", "session": 4, "amount": 2.5},
            timeout=(3.0, 10.0),
        )


@pytest.mark.parametrize("session", [None, True, 0.0, "7"])
def test_invalid_session_is_not_cached(session):
    auth = create_autospec(IAuthorizationSource)
    auth.login.return_value = R(R.SUCCEED, session)
    client = Client(auth, create_autospec(IAccountDataSource))
    manager = client.get_account_manager()
    assert manager.login("test", "sample") is None
    assert manager.get_exceptions()[0].response.code == R.INCORRECT_RESPONSE
    assert not manager.active_accounts


def test_stale_account_cannot_close_a_new_session():
    auth = create_autospec(IAuthorizationSource)
    auth.register.return_value = R(R.SUCCEED, 1)
    auth.login.return_value = R(R.SUCCEED, 2)
    auth.logout.return_value = R(R.SUCCEED)
    client = Client(auth, create_autospec(IAccountDataSource))
    old = client.register("test", "sample")
    auth.register.assert_called_once_with("test", "encoded_sample")
    assert client.logout(old)
    assert old.active_session is None
    current = client.login("test", "sample")
    with pytest.raises(OperationException) as error:
        client.logout(old)
    assert error.value.response.code == R.NOT_LOGGED
    auth.logout.assert_called_once_with("test", 1)
    assert current.active_session == 2


def test_zero_is_a_valid_java_session():
    auth = create_autospec(IAuthorizationSource)
    auth.register.return_value = R(R.SUCCEED, 0)
    auth.logout.return_value = R(R.SUCCEED)
    client = Client(auth, create_autospec(IAccountDataSource))
    account = client.register("first", "sample")
    assert account.active_session == 0
    assert client.logout(account)
    auth.logout.assert_called_once_with("first", 0)
