from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


class Client:
    def __init__(
        self,
        auth_source: str | IAuthorizationSource | None,
        data_source: IAccountDataSource | None = None,
    ) -> None:
        if isinstance(auth_source, str):
            api = ApiClient(auth_source)
            self.account_manager = AccountManager(api, api)
        else:
            self.account_manager = AccountManager(auth_source, data_source)

    def get_account_manager(self) -> AccountManager:
        return self.account_manager

    def _handle_errors(self, start: int, *codes: int) -> None:
        for error in self.account_manager.get_exceptions()[start:]:
            if error.response.code in (
                Response.NULL_ARGUMENT,
                Response.UNDEFINED_ERROR,
                Response.CONNECTION_ERROR,
                *codes,
            ):
                raise error
            print(error)

    def register(self, login: str | None, password: str | None) -> Account | None:
        start = len(self.account_manager.get_exceptions())
        account = self.account_manager.register(login, password)
        if account is None:
            self._handle_errors(start, Response.ALREADY_INITIATED)
        return account

    def login(self, login: str | None, password: str | None) -> Account | None:
        start = len(self.account_manager.get_exceptions())
        account = self.account_manager.login(login, password)
        if account is None:
            self._handle_errors(
                start, Response.ALREADY_LOGGED, Response.NO_USER_INCORRECT_PASSWORD
            )
        return account

    def logout(self, account: Account | None) -> bool:
        start = len(self.account_manager.get_exceptions())
        result = self.account_manager.logout(account)
        if not result:
            self._handle_errors(start, Response.NOT_LOGGED, Response.INCORRECT_SESSION)
        return result

    @staticmethod
    def _amount(response: Response) -> float:
        if response.code == Response.SUCCEED and isinstance(response.body, float):
            return response.body
        if response.code == Response.INCORRECT_RESPONSE:
            print(response)
            return float("nan")
        raise OperationException(response)

    @staticmethod
    def get_balance(account: Account) -> float:
        return Client._amount(account.get_balance())

    @staticmethod
    def withdraw(account: Account, amount: float) -> float:
        return Client._amount(account.withdraw(amount))

    @staticmethod
    def deposit(account: Account, amount: float) -> float:
        return Client._amount(account.deposit(amount))
