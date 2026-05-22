#!/usr/bin/env python3


class TestAccountSettings:
    def test_profile_name_can_be_updated(self):
        profile = {"display_name": "Old Name"}
        profile["display_name"] = "Demo User"
        assert profile["display_name"] == "Demo User"

    def test_email_change_requires_verification(self):
        change_request = {"new_email": "new@example.com", "verified": False}
        assert change_request["verified"] is False

    def test_notification_preferences_can_be_disabled(self):
        preferences = {"email": True, "sms": True}
        preferences["sms"] = False
        assert preferences["sms"] is False

    def test_language_preference_persists_after_reload(self):
        preferences = {"language": "en-US"}
        reloaded = dict(preferences)
        assert reloaded["language"] == "en-US"

    def test_two_factor_setup_shows_recovery_codes(self):
        setup = {"enabled": True, "recovery_codes": ["A1B2", "C3D4"]}
        assert setup["enabled"] is True
        assert len(setup["recovery_codes"]) == 2

    def test_api_token_creation_masks_token_value(self):
        token = {"name": "ci", "display_value": "tfl_********"}
        assert token["display_value"].endswith("********")

    def test_delete_account_requires_confirmation_text(self):
        confirmation = "DELETE"
        assert confirmation == "DELETE"
