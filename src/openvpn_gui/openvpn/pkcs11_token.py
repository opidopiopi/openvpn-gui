import re
from dataclasses import dataclass
from cryptography import x509
import base64


@dataclass
class PKCS_11_Token:
    name: str
    token_id: str
    certificate: x509.Certificate


def parse_from(message: str) -> PKCS_11_Token:
    _, token_id, certificate = message.split(",", 3)

    split_name = token_id.encode().decode("unicode-escape").split("/")

    name = f"{split_name[3]} Slot: {split_name[4]}"

    return PKCS_11_Token(
        name, token_id, x509.load_der_x509_certificate(base64.b64decode(certificate))
    )
