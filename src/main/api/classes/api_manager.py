from typing import Any

from src.main.api.steps.admin_steps import AdminSteps
from src.main.api.steps.users_steps import UsersSteps


class ApiManager:
    def __init__(self, created_obj: list[Any]):
        self.admin_steps = AdminSteps(created_obj)
        self.user_steps = UsersSteps(created_obj)
