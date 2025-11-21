import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.requests.login_user_requester import LoginUserRequester
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requests.create_user_requester import CreateUserRequester


@pytest.mark.api
class TestUserLogin:
    def test_login_admin(self):
        auth_request_admin = LoginUserRequest(username="admin", password="123456")

        response_auth_admin = LoginUserRequester(
            request_spec=RequestSpecs.unauth_headers(),
            response_spec=ResponseSpecs.request_ok()
        ).post(auth_request_admin)

        assert auth_request_admin.username == response_auth_admin.user.username
        assert response_auth_admin.user.role == "ROLE_ADMIN"

    def test_login_user(self):
        create_user_request = CreateUserRequest(username="Max11x12314", password="Pas!sw0rd", role="ROLE_USER")

        CreateUserRequester(
            request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
            response_spec=ResponseSpecs.request_ok()
        ).post(create_user_request)

        auth_request_admin = LoginUserRequest(username="Max11x12314", password="Pas!sw0rd")

        response_auth_user = LoginUserRequester(
            request_spec=RequestSpecs.unauth_headers(),
            response_spec=ResponseSpecs.request_ok()
        ).post(auth_request_admin)


        assert auth_request_admin.username == response_auth_user.user.username
        assert response_auth_user.user.role == "ROLE_USER"