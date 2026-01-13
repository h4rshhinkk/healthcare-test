from cryptography.fernet import Fernet
from django.conf import settings

fernet = Fernet(settings.FIELD_ENCRYPTION_KEY)

def encrypt_value(value: str) -> bytes:
    return fernet.encrypt(value.encode())


def decrypt_value(value: bytes) -> str:
    return fernet.decrypt(value).decode()


def mask_ssn(ssn: str) -> str:
    # 000-12-3456 → ***-**-3456 - how the ssn visible 
    return "***-**-" + ssn[-4:]
