import random

import pytest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_account_request import CreateCreditUserRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest


@pytest.fixture
def create_user_request(api_manager):
    create_user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(create_user_request)
    return create_user_request

@pytest.fixture
def credit_user_request(api_manager):
    create_credit_user_request = RandomModelGenerator.generate(CreateCreditUserRequest)
    api_manager.admin_steps.create_user(create_credit_user_request)
    return create_credit_user_request


@pytest.fixture
def get_account_id(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)

    amount = round(random.uniform(1000, 9000), 2)
    return DepositAccountRequest(
        accountId=response.id,
        amount=amount
    )

@pytest.fixture
def get_account_id_negative(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)

    amount = round(random.uniform(0, 999), 2)
    return DepositAccountRequest(
        accountId=response.id,
        amount=amount
    )

