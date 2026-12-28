import os
import unittest
from unittest.mock import patch

from app import create_app


class BirthdayPrivacyTests(unittest.TestCase):
    def test_greeting_uses_environment_names(self):
        with patch.dict(
            os.environ,
            {
                "BIRTHDAY_RECIPIENT": "Demo Recipient",
                "BIRTHDAY_SENDER": "Demo Sender",
            },
        ):
            client = create_app().test_client()

        response = client.get("/surprise")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Demo Recipient", response.data)
        self.assertIn(b"Demo Sender", response.data)

    def test_private_message_storage_routes_are_not_exposed(self):
        client = create_app().test_client()

        self.assertEqual(client.post("/save-message").status_code, 404)
        self.assertEqual(client.get("/get-messages").status_code, 404)


if __name__ == "__main__":
    unittest.main()
