import random

import pytest
from api.classes.api_manager import ApiManager
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest


@pytest.mark.api
class TestRepayAccount:
    def test_credit_repay(self, db_session: Session, api_manager: ApiManager, credit_user_request):
        account = api_manager.user_steps.create_account(credit_user_request)
        account_id = account.id
        amount = round(random.uniform(5000, 15000))
        term_months = random.randint(1, 60)
        credit_account_request_params = CreditAccountRequest(accountId=account_id, amount=amount, termMonths=term_months)
        response_credit_account = api_manager.user_steps.credit_account(credit_user_request, credit_account_request_params)
        credit_id = response_credit_account.creditId

        credit_repay_request = CreditRepayRequest(creditId=credit_id, accountId=account_id, amount=amount)

        api_manager.user_steps.credit_repay(credit_user_request, credit_repay_request)

        credit_from_db = Credit.get_credit(db_session, credit_id)
        assert credit_from_db.balance == 0


    def test_negative_credit_repay(self, db_session: Session, api_manager: ApiManager, credit_user_request):
        account = api_manager.user_steps.create_account(credit_user_request)
        account_id = account.id
        amount = round(random.uniform(5000, 15000))
        term_months = random.randint(1, 60)
        credit_account_request_params = CreditAccountRequest(accountId=account_id, amount=amount, termMonths=term_months)
        response_credit_account = api_manager.user_steps.credit_account(credit_user_request, credit_account_request_params)
        credit_id = response_credit_account.creditId

        credit_repay_request = CreditRepayRequest(creditId=credit_id, accountId=account_id, amount=amount + 1)

        api_manager.user_steps.credit_repay_negative(credit_user_request, credit_repay_request)

        credit_from_db = Credit.get_credit(db_session, credit_id)
        assert credit_from_db.balance != 0

