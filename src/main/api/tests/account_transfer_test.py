import pytest
from api.classes.api_manager import ApiManager
from sqlalchemy.orm import Session

from src.main.api.db.crud.transaction_crud import TransactionCrud as Transaction
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account_user(self, db_session: Session,
                                   api_manager: ApiManager,
                                   create_user_request: CreateUserRequest,
                                   transfer_account: TransferAccountRequest):

        transfer_account_response = api_manager.user_steps.transfer_account(create_user_request, transfer_account)
        assert transfer_account_response.fromAccountIdBalance == 0, 'Баланс после перевода не изменился'

        transfer_from_db = Transaction.get_transaction_by_id(db_session, transfer_account.fromAccountId)
        assert transfer_from_db.amount == transfer_account.amount, 'Сумма перевода в бд отличается от указанной'


    def test_transfer_account_user_negative(self, db_session: Session,
                                   api_manager: ApiManager,
                                   create_user_request: CreateUserRequest,
                                   transfer_account_negative: TransferAccountRequest):


        api_manager.user_steps.transfer_account_negative(create_user_request, transfer_account_negative)

        transfer_from_db = Transaction.get_transaction_by_id(db_session, transfer_account_negative.toAccountId)
        assert transfer_from_db is None, 'Транзакция выполнена'