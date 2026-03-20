"""CORS configuration for django-cors-headers.

Imported into settings (see base.py). Driven by environment variables:
    CORS_ALLOWED_ORIGINS=https://app.example.com,https://admin.example.com
    CORS_ALLOW_CREDENTIALS=false
    CORS_ALLOW_ALL_ORIGINS=false   # development only, never in production
"""
import os

from corsheaders.defaults import default_headers

__all__: list[str] = [
    "CORS_ALLOWED_ORIGINS",
    "CORS_ALLOW_ALL_ORIGINS",
    "CORS_ALLOW_CREDENTIALS",
    "CORS_ALLOW_HEADERS",
    "CORS_EXPOSE_HEADERS",
    "CORS_PREFLIGHT_MAX_AGE",
    "CORS_URLS_REGEX",
]


def _env_csv(name: str) -> list[str]:
    return [value.strip() for value in os.environ.get(name, "").split(",") if value.strip()]

def _env_bool(name: str, default: bool = False) -> bool:
    """Parse a boolean environment variable."""
    value = os.environ.get(name)

    if value is None:
        return default

    normalized = value.strip().lower()

    if normalized in {"true", "1", "yes", "on"}:
        return True

    if normalized in {"false", "0", "no", "off"}:
        return False

    raise ValueError(f"Invalid boolean value for {name}: {value!r}")


CORS_ALLOWED_ORIGINS: list[str] = _env_csv("CORS_ALLOWED_ORIGINS")
CORS_ALLOW_ALL_ORIGINS: bool = _env_bool("CORS_ALLOW_ALL_ORIGINS")
CORS_ALLOW_CREDENTIALS: bool = _env_bool("CORS_ALLOW_CREDENTIALS")

CORS_ALLOW_HEADERS: tuple[str, ...] = (*default_headers, "x-request-id")
CORS_EXPOSE_HEADERS: list[str] = ["x-request-id"]
CORS_PREFLIGHT_MAX_AGE: int = 86400  # seconds
CORS_URLS_REGEX: str = r"^/api/.*$"  # only API routes, not /admin/