import pytest
from api.classes.api_manager import ApiManager
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.credit_account_request import (
    CreateCreditUserRequest,
    CreditAccountRequest,
)


@pytest.mark.api
class TestCreditAccount:
    def test_credit_account_user(self, db_session: Session,
                                 api_manager: ApiManager,
                                 credit_user_request: CreateCreditUserRequest,
                                 credit_account: CreditAccountRequest):

        response = api_manager.user_steps.credit_account(credit_user_request, credit_account)

        credit_from_db = Credit.get_credit(db_session, response.creditId)
        assert credit_from_db.amount == credit_account.amount, 'Сумма Транша в бд отличается от суммы в запросе'


    def test_negative_credit_account_user(self, db_session: Session,
                                 api_manager: ApiManager,
                                 credit_user_request: CreateCreditUserRequest,
                                 credit_account_negative: CreditAccountRequest):

        api_manager.user_steps.credit_account_negative(credit_user_request, credit_account_negative)

        





