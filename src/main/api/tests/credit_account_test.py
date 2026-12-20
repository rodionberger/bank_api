import random

import pytest
from api.classes.api_manager import ApiManager
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.credit_account_request import CreditAccountRequest


@pytest.mark.api
class TestCreditAccount:
    def test_credit_account_user(self, db_session: Session, api_manager: ApiManager, credit_user_request: CreditAccountRequest):
        account = api_manager.user_steps.create_account(credit_user_request)
        account_id = account.id
        amount = round(random.uniform(5000, 15000), 2)
        term_months = random.randint(1, 60)
        credit_account_request_params = CreditAccountRequest(accountId=account_id, amount=amount, termMonths=term_months)
        response = api_manager.user_steps.credit_account(credit_user_request, credit_account_request_params)

        credit_from_db = Credit.get_credit(db_session, response.creditId)
        assert credit_from_db.amount == credit_account_request_params.amount


    def test_negative_credit_account_user(self, db_session: Session, api_manager: ApiManager, credit_user_request: CreditAccountRequest):
        account = api_manager.user_steps.create_account(credit_user_request)
        account_id = account.id
        amount = round(random.uniform(0, 5000), 2)
        term_months = random.randint(1, 60)
        credit_account_request_params = CreditAccountRequest(accountId=account_id, amount=amount, termMonths=term_months)
        api_manager.user_steps.credit_account_negative(credit_user_request, credit_account_request_params)

        





