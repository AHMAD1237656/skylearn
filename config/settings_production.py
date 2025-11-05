"""Production settings overrides for the project.

Use this module by setting the environment variable:

DJANGO_SETTINGS_MODULE=config.settings_production

or by setting your host/service to use this settings module. This file imports all
defaults from `config.settings` and then overrides them with production-safe
values read from environment variables.
"""
from .settings import *  # noqa: F401,F403

from decouple import config
import dj_database_url

# SECURITY
SECRET_KEY = config("SECRET_KEY")
DEBUG = config("DEBUG", default=False, cast=bool)

# Hosts
ALLOWED_HOSTS = [h.strip() for h in config("ALLOWED_HOSTS", default="").split(",") if h.strip()]

# Database
DATABASE_URL = config("DATABASE_URL", default=None)
if DATABASE_URL:
    DATABASES["default"] = dj_database_url.parse(DATABASE_URL, conn_max_age=600)

# Security hardening
SECURE_SSL_REDIRECT = config("SECURE_SSL_REDIRECT", default=True, cast=bool)
SESSION_COOKIE_SECURE = config("SESSION_COOKIE_SECURE", default=True, cast=bool)
CSRF_COOKIE_SECURE = config("CSRF_COOKIE_SECURE", default=True, cast=bool)
SECURE_HSTS_SECONDS = config("SECURE_HSTS_SECONDS", default=3600, cast=int)
SECURE_HSTS_INCLUDE_SUBDOMAINS = config("SECURE_HSTS_INCLUDE_SUBDOMAINS", default=True, cast=bool)
SECURE_HSTS_PRELOAD = config("SECURE_HSTS_PRELOAD", default=False, cast=bool)

# Static files served via WhiteNoise (already configured in base settings)
# Ensure STATIC_ROOT exists and collectstatic has been run during deploy.

# Logging: keep as in base settings but ensure production-level verbosity
LOGGING["root"]["level"] = "INFO"

# Any other production-only settings can be added here.
