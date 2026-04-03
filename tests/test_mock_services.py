from unittest.mock import Mock

from app.services import send_welcome_email


def test_send_welcome_email_calls_email_service_once():
    fake_service = Mock()
    fake_service.send.return_value = True

    result = send_welcome_email(fake_service, "alice@example.com")

    assert result is True
    fake_service.send.assert_called_once_with(
        "alice@example.com",
        "Bienvenue alice@example.com !",
    )
