"""Generate a password locally using the operating system's randomness."""

import secrets
import string

ALPHABET = string.ascii_letters + string.digits + string.punctuation


def generate_password(length: int = 12) -> str:
    """Return a password of the requested length."""
    if type(length) is not int or length < 1:
        raise ValueError("Length must be a positive integer")
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


if __name__ == "__main__":
    print(generate_password())
