import pytest
from api.models.credit_repay_request import CreditRepayRequest
from api.models.transfer_account_request import TransferAccountRequest

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_account_request import (
    CreateCreditUserRequest,
    CreditAccountRequest,
)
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

    amount = RandomModelGenerator.generate_amount_for_dep()
    return DepositAccountRequest(
        accountId=response.id,
        amount=amount
    )

@pytest.fixture
def get_account_id_negative(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)

    amount = RandomModelGenerator.generate_amount_for_dep_negative()
    return DepositAccountRequest(
        accountId=response.id,
        amount=amount
    )

@pytest.fixture
def transfer_account(api_manager, create_user_request, get_account_id):
    api_manager.user_steps.deposit_account(create_user_request, get_account_id)

    user_2 = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_2)
    response_create_account_2 = api_manager.user_steps.create_account(user_2)

    return TransferAccountRequest(
        fromAccountId=get_account_id.accountId,
        toAccountId=response_create_account_2.id,
        amount=get_account_id.amount,
    )

@ pytest.fixture
def transfer_account_negative(api_manager, create_user_request, get_account_id):
    api_manager.user_steps.deposit_account(create_user_request, get_account_id)

    user_2 = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_2)
    response_create_account_2 = api_manager.user_steps.create_account(user_2)
    to_account_id = response_create_account_2.id

    return TransferAccountRequest(
        fromAccountId=get_account_id.accountId,
        toAccountId=to_account_id,
        amount=get_account_id.amount + 1
        )

@pytest.fixture
def credit_account(api_manager, credit_user_request):
    account = api_manager.user_steps.create_account(credit_user_request)
    amount = RandomModelGenerator.generate_amount()
    term_months = RandomModelGenerator.generate_term_months()

    return CreditAccountRequest(
        accountId=account.id,
        amount=amount,
        termMonths=term_months
    )

@pytest.fixture
def credit_account_negative(api_manager, credit_user_request):
    account = api_manager.user_steps.create_account(credit_user_request)
    account_id = account.id
    amount = RandomModelGenerator.generate_amount_negative()
    term_months = RandomModelGenerator.generate_term_months()

    return CreditAccountRequest(
        accountId=account_id,
        amount=amount,
        termMonths=term_months
    )

@pytest.fixture
def credit_repay(api_manager, credit_user_request):
    account = api_manager.user_steps.create_account(credit_user_request)
    amount = RandomModelGenerator.generate_amount()
    term_months = RandomModelGenerator.generate_term_months()
    credit_account_request_params = CreditAccountRequest(accountId=account.id, amount=amount, termMonths=term_months)
    response_credit_account = api_manager.user_steps.credit_account(credit_user_request, credit_account_request_params)

    return CreditRepayRequest(
        creditId=response_credit_account.creditId,
        accountId=account.id,
        amount=amount
    )

@pytest.fixture
def credit_repay_negative(api_manager, credit_user_request):
    account = api_manager.user_steps.create_account(credit_user_request)
    amount = RandomModelGenerator.generate_amount()
    term_months = RandomModelGenerator.generate_term_months()
    credit_account_request_params = CreditAccountRequest(
        accountId=account.id,
        amount=amount,
        termMonths=term_months
    )
    response_credit_account = api_manager.user_steps.credit_account(
        credit_user_request, credit_account_request_params
    )

    return CreditRepayRequest(
        creditId=response_credit_account.creditId,
        accountId=account.id,
        amount=amount + 1
    )
