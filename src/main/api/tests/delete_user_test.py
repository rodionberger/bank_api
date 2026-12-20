import requests

from src.main.api.models.login_user_request import LoginUserRequest


class TestDeleteAllUser:
    def test_delete_account(self):
        login_user_request = LoginUserRequest(username="admin", password="123456")
        login_admin_response = requests.post(
            url="http://localhost:4111/api/auth/token/login",
            json=login_user_request.model_dump(),
            headers={
                "Content-Type": "application/json",
                "accept": "application/json"
            }
        )

        assert login_admin_response.json()["user"]["username"] == "admin"
        assert login_admin_response.json()["user"]["role"] == "ROLE_ADMIN"
        assert login_admin_response.status_code == 200
        token = login_admin_response.json().get("token")

        delete_user_response = requests.delete(
            url = "http://localhost:4111/api/admin/users",
            headers = {
                "accept": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )

        assert delete_user_response.status_code == 200



