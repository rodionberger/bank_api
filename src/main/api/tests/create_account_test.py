import pytest
from api.classes.api_manager import ApiManager
from api.models.create_user_request import CreateUserRequest
from sqlalchemy.orm import Session

from src.main.api.db.crud.account_crud import AccountCrudDb as Account


@pytest.mark.api
class TestCreateAccount:
    def test_create_account(self, db_session: Session,
                            api_manager: ApiManager,
                            create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0, 'Аккаунт не создался'

        account_from_db = Account.get_account_by_id(db_session, response.id)

        assert account_from_db.id == response.id, 'Аккаунт не найден по id'
        assert account_from_db.balance is not None, 'Баланс не заполнен'