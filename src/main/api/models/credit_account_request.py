from typing import Annotated

from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_user_request import CreateUserRequest


class CreateCreditUserRequest(CreateUserRequest):
    username: Annotated[str, CreationRule(regex=r'^[a-zA-Z0-9]{3,15}$')]
    password: Annotated[str, CreationRule(regex=r'^[a-z]{1}[A-Z]{3}[0-9]{2}[!@$]{2}$')]
    role: Annotated[str, CreationRule(regex=r'^ROLE_CREDIT_SECRET')]



class CreditAccountRequest(BaseModel):
    accountId: int
    amount: float
    termMonths: int