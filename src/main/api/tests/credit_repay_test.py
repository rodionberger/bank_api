import pytest
from api.classes.api_manager import ApiManager
from sqlalchemy.orm import Session

from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit
from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest


@pytest.mark.api
class TestRepayAccount:
    def test_credit_repay(self, db_session: Session,
                          api_manager: ApiManager,
                          credit_user_request: CreditAccountRequest,
                          credit_repay: CreditRepayRequest):
        response = api_manager.user_steps.credit_repay(credit_user_request, credit_repay)

        credit_from_db = Credit.get_credit(db_session, response.creditId)
        assert credit_from_db.balance == 0, 'После закрытия кредита баланс отличается от нуля'


    def test_negative_credit_repay(self, db_session: Session,
                          api_manager: ApiManager,
                          credit_user_request: CreditAccountRequest,
                          credit_repay_negative: CreditRepayRequest):
        api_manager.user_steps.credit_repay_negative(credit_user_request, credit_repay_negative)

        credit_from_db = Credit.get_credit(db_session, credit_repay_negative.creditId)
        assert credit_from_db.balance != 0, 'После закрытия кредита баланс отличается от нуля'

