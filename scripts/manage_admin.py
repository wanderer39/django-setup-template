#!/usr/bin/env python
"""Create or reset a Django superuser using environment variables.

Reads:
    DJANGO_SUPERUSER_USERNAME
    DJANGO_SUPERUSER_EMAIL
    DJANGO_SUPERUSER_PASSWORD

Usage:
    python scripts/manage_admin.py
    python scripts/manage_admin.py --reset-password
"""
import os
import sys
from pathlib import Path
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import cast

BASE_DIR: Path = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# Configure Django settings.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django

django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django.db import transaction


def get_user_cls() -> type[AbstractUser]:
    """Return the active user model, typed as AbstractUser for type checkers.

    Valid as long as AUTH_USER_MODEL subclasses AbstractUser (true for the
    default User and for most custom models).
    """
    return cast("type[AbstractUser]", get_user_model())

@dataclass(frozen=True)
class SuperuserCredentials:
    """Immutable container for superuser credentials parsed from environment data."""
    username: str
    email: str
    password: str = field(repr=False)


def extract_superuser_credentials(env: Mapping[str, str]) -> SuperuserCredentials | None:
    """Extract superuser credentials from an environment mapping.
    Args:
        env: Mapping representing environment variables (e.g., ``os.environ`` or a parsed ``.env`` dictionary).
    Returns:
        A ``SuperuserCredentials`` instance when both username and password are present, otherwise ``None``.
    """
    username: str = env.get("DJANGO_SUPERUSER_USERNAME", "").strip()
    email: str = env.get("DJANGO_SUPERUSER_EMAIL", "").strip()
    password: str = env.get("DJANGO_SUPERUSER_PASSWORD", "").strip()

    # Require both username and password so callers can distinguish missing credentials from valid superuser config.
    if not username or not password:
        return None

    return SuperuserCredentials(username, email, password)


def should_reset_password(args: Sequence[str]) -> bool:
    if not args:
        return False

    if len(args) == 1 and args[0] == "--reset-password":
        return True

    raise ValueError("Usage: manage_admin.py [--reset-password]")


def create_superuser(username: str, email: str, password: str) -> str:
    user_model = get_user_cls()
    clean_username: str = username.strip()
    clean_email: str = email.strip()

    if not (clean_username and password):
        return "Username and password are required."

    if user_model.objects.filter(is_superuser=True).exists():
        return "SuperUser already exists."

    if user_model.objects.filter(username__iexact=clean_username).exists():
        return "Username already taken."

    if clean_email and user_model.objects.filter(email__iexact=clean_email).exists():
        return "Email already taken."

    with transaction.atomic():
        user_model.objects.create_superuser(clean_username, clean_email, password)

    return "Superuser created successfully."


def reset_superuser_password(username: str, password: str) -> str:
    user_model = get_user_cls()
    clean_username: str = username.strip()


    if not password:
        return "Password is required."

    user = user_model.objects.filter(username=clean_username).first()

    if user is None:
        return "Username not found."

    if not user.is_superuser:
        return "User is not a superuser."

    with transaction.atomic():
        user.set_password(password)
        user.save(update_fields=["password"])

    return "Superuser password reset successfully."


def main() -> int:
    try:
        reset_password: bool = should_reset_password(sys.argv[1:])
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    credentials: SuperuserCredentials | None = extract_superuser_credentials(os.environ)
    if credentials is None:
        print("Superuser credentials not set; skipping.")
        return 0

    if reset_password:
        message = reset_superuser_password(credentials.username, credentials.password)
    else:
        message = create_superuser(credentials.username, credentials.email, credentials.password)

    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
