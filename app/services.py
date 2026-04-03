def send_welcome_email(email_service, to: str) -> bool:
    message = f"Bienvenue {to} !"
    return email_service.send(to, message)
