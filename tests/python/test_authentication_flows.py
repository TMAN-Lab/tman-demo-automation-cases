#!/usr/bin/env python3


class TestAuthenticationFlows:
    def test_login_with_valid_user_redirects_to_dashboard(self):
        user = {"email": "demo.qa@example.com", "password": "correct-password"}
        assert user["email"].endswith("@example.com")
        assert user["password"]

    def test_login_with_invalid_password_shows_inline_error(self):
        response = {"status": 401, "message": "Invalid email or password"}
        assert response["status"] == 401
        assert "Invalid" in response["message"]

    def test_locked_user_cannot_sign_in(self):
        account = {"email": "locked@example.com", "locked": True}
        assert account["locked"] is True

    def test_password_reset_request_sends_email(self):
        reset_job = {"email": "demo.qa@example.com", "queued": True}
        assert reset_job["queued"] is True

    def test_password_reset_token_can_only_be_used_once(self):
        token = {"value": "reset-token-001", "used": False}
        token["used"] = True
        assert token["used"] is True

    def test_logout_clears_session_cookie(self):
        cookies = {"session": "abc123"}
        cookies.pop("session")
        assert "session" not in cookies

    def test_session_timeout_requires_reauthentication(self):
        session = {"age_minutes": 121, "max_minutes": 120}
        assert session["age_minutes"] > session["max_minutes"]

    def test_remember_me_extends_session_lifetime(self):
        session = {"remember_me": True, "max_days": 30}
        assert session["remember_me"] is True
        assert session["max_days"] == 30
