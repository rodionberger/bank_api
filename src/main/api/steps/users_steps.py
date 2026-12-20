from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import (
    ValidateCrudRequester,
)
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_account_request import (
    CreateCreditUserRequest,
    CreditAccountRequest,
)
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UsersSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response



    def deposit_account(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(deposit_account_request)
        return response

    def deposit_account_negative(self, create_user_request: CreateUserRequest, deposit_account_request: DepositAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(deposit_account_request)
        return response

    def transfer_account(self, create_user_request: CreateUserRequest, transfer_account_request: TransferAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(transfer_account_request)
        return response

    def transfer_account_negative(self, create_user_request: CreateUserRequest, transfer_account_request: TransferAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_unprocessable()
        ).post(transfer_account_request)
        return response


    def credit_account(self, create_credit_user: CreateCreditUserRequest, credit_account_request: CreditAccountRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_credit_user.username, create_credit_user.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_account_request)
        return response

    def credit_account_negative(self, create_credit_user: CreateCreditUserRequest, credit_account_request: CreditAccountRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(create_credit_user.username, create_credit_user.password),
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_bad()
        ).post(credit_account_request)
        return response

    def credit_repay(self, create_credit_user: CreateCreditUserRequest, credit_repay: CreditRepayRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_credit_user.username, create_credit_user.password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay)
        return response

    def credit_repay_negative(self, create_credit_user: CreateCreditUserRequest, credit_repay: CreditRepayRequest):
        response = CrudRequester(
            RequestSpecs.auth_headers(create_credit_user.username, create_credit_user.password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_unprocessable()
        ).post(credit_repay)
        return response