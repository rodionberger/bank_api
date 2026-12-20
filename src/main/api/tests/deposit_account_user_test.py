import pytest
from api.classes.api_manager import ApiManager
from api.models.create_user_request import CreateUserRequest
from api.models.deposit_account_request import DepositAccountRequest
from sqlalchemy.orm import Session

from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestDepositAccount:
    def test_deposit_account_user(self, db_session: Session,
                                  api_manager: ApiManager,
                                  create_user_request: CreateUserRequest,
                                  get_account_id: DepositAccountRequest):
        deposit_response = api_manager.user_steps.deposit_account(create_user_request, get_account_id)

        assert deposit_response.balance > 0

        deposit_response_from_db = Account.get_account_by_id(db_session, deposit_response.id)
        assert deposit_response_from_db.balance == deposit_response.balance

    def test_deposit_account_negative(self, db_session: Session,
                                      api_manager: ApiManager,
                                      create_user_request: CreateUserRequest,
                                      get_account_id_negative):
        api_manager.user_steps.deposit_account_negative(create_user_request, get_account_id_negative)

        deposit_response_from_db = Account.get_account_by_id(db_session, get_account_id_negative.accountId)
        assert deposit_response_from_db.balance == 0





