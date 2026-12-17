# Python password generator

Generate passwords locally with Python's `secrets` module. Each character is independently selected from ASCII letters, digits and punctuation. A particular character class is never guaranteed.

## Quick start

Use Python 3.8+ with no third-party dependencies.

```sh
python3 Password_generator.py
python3 -m unittest -v
```

The command prints a 12-character password to your terminal. Avoid running it in recorded sessions or CI logs.

## Use in Python

```python
from Password_generator import generate_password

password = generate_password(24)
```

Imports are silent. A non-integer or non-positive length raises `ValueError`.
