from http import HTTPStatus

import requests
from requests import Response

from src.main.api.models.credit_account_request import CreditAccountRequest
from src.main.api.models.credit_repay_response import CreditRepayResponse
from src.main.api.request.requester import Requester


class CreditRepayRequester(Requester):
    def post(self, credit_account_request: CreditAccountRequest) -> CreditRepayResponse| Response:
        url=f"{self.base_url}credit/repay"
        response = requests.post(
            url=url,
            json=credit_account_request.model_dump(),
            headers = self.headers
        )
        if response.status_code == HTTPStatus.OK:
            return CreditRepayResponse(**response.json())
        return response