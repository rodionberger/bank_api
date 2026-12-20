import pytest
from api.classes.api_manager import ApiManager
from api.models.deposit_account_request import DepositAccountRequest
from sqlalchemy.orm import Session

from src.main.api.db.crud.transaction_crud import TransactionCrud as Transaction
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest


@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account_user(self, db_session: Session, api_manager: ApiManager,create_user_request: CreateUserRequest, get_account_id: DepositAccountRequest):
        api_manager.user_steps.deposit_account(create_user_request, get_account_id)

        user_2 = RandomModelGenerator.generate(CreateUserRequest)
        api_manager.admin_steps.create_user(user_2)
        response_create_account_2 = api_manager.user_steps.create_account(user_2)
        to_account_id = response_create_account_2.id

        transfer_account_request = TransferAccountRequest(
            fromAccountId=get_account_id.accountId,
            toAccountId=to_account_id,
            amount=get_account_id.amount
        )

        transfer_account_response = api_manager.user_steps.transfer_account(create_user_request, transfer_account_request)
        assert transfer_account_response.fromAccountIdBalance >= 0

        transfer_from_db = Transaction.get_transaction_by_id(db_session, transfer_account_request.fromAccountId)
        assert transfer_from_db.amount == transfer_account_request.amount


    def test_transfer_account_user_negative(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest, get_account_id: DepositAccountRequest):
        api_manager.user_steps.deposit_account(create_user_request, get_account_id)

        user_2 = RandomModelGenerator.generate(CreateUserRequest)
        api_manager.admin_steps.create_user(user_2)
        response_create_account_2 = api_manager.user_steps.create_account(user_2)
        to_account_id = response_create_account_2.id

        transfer_account_request = TransferAccountRequest(
            fromAccountId=get_account_id.accountId,
            toAccountId=to_account_id,
            amount=get_account_id.amount + 1
        )

        api_manager.user_steps.transfer_account_negative(create_user_request, transfer_account_request)

        transfer_from_db = Transaction.get_transaction_by_id(db_session, transfer_account_request.toAccountId)
        assert transfer_from_db is None




