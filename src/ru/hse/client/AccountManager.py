from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response


class AccountManager:
    server_auth_data: IAuthorizationSource
    server_accounts_data: IAccountDataSource

    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ) -> None:
        self.exceptions_list: list[OperationException] = []
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException(Response(Response.ALREADY_INITIATED))
        if auth_source is None or data_source is None:
            raise OperationException(Response(Response.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        # Формат учебного API. Префикс не обеспечивает защиту пароля.
        return f"encoded_{password}" if password else None

    def register(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(login, password, register=True)

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(login, password, register=False)

    def _authenticate(
        self, login: str | None, password: str | None, *, register: bool
    ) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self.register_exception(
                OperationException(Response(Response.NULL_ARGUMENT))
            )
            return None
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                error = self._duplicate(active, register)
                self.register_exception(OperationException(error))
                return None
            action = self.call_register if register else self.call_login
            response = action(login, encoded)
            if isinstance(response.body, Account) and response.code == Response.SUCCEED:
                self.active_accounts[login] = response.body
                return response.body
            self.register_exception(OperationException(response))
            return None

    @staticmethod
    def _duplicate(active: Account, register: bool) -> Response:
        if register:
            return Response(Response.ALREADY_INITIATED)
        return Response(Response.ALREADY_LOGGED, active.active_session)

    def call_register(self, login: str, password: str) -> Response:
        response = self.server_auth_data.register(login, password)
        return self._open_session(login, response, (Response.ALREADY_INITIATED,))

    def call_login(self, login: str, password: str) -> Response:
        response = self.server_auth_data.login(login, password)
        return self._open_session(
            login,
            response,
            (Response.NO_USER_INCORRECT_PASSWORD, Response.ALREADY_LOGGED),
        )

    def _open_session(
        self, login: str, response: Response, errors: tuple[int, ...]
    ) -> Response:
        if response.code in (
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
            *errors,
        ):
            return response
        session = response.body
        if response.code != Response.SUCCEED or type(session) is not int:
            return Response(Response.INCORRECT_RESPONSE, response)
        account = Account(login)
        account.active_session = session
        account.init_data_storage(self.server_accounts_data)
        return Response(Response.SUCCEED, account)

    def call_logout(self, account: Account) -> Response:
        session = account.get_active_session()
        if session is None:
            return Response(Response.NOT_LOGGED)
        response = self.server_auth_data.logout(account.get_login(), session)
        if response.code in (
            Response.SUCCEED,
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
            Response.NOT_LOGGED,
            Response.INCORRECT_SESSION,
        ):
            return response
        return Response(Response.INCORRECT_RESPONSE, response)

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self.register_exception(
                OperationException(Response(Response.NULL_ARGUMENT))
            )
            return False
        with self.accounts_lock:
            login = account.get_login()
            if self.active_accounts.get(login) is not account:
                self.register_exception(
                    OperationException(Response(Response.NOT_LOGGED))
                )
                return False
            response = self.call_logout(account)
            if response.code == Response.SUCCEED:
                del self.active_accounts[login]
                account.active_session = None
                return True
            self.register_exception(OperationException(response))
            return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return self.exceptions_list.copy()
