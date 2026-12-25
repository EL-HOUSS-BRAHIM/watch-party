"""Production settings for isolated Coolify deployments."""

from .production import *  # noqa: F403

# Home-lab PostgreSQL runs on the private Compose network. Keep production
# security settings, but do not require TLS for this private container link.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": config("DB_NAME"),  # noqa: F405
        "USER": config("DB_USER"),  # noqa: F405
        "PASSWORD": config("DB_PASSWORD"),  # noqa: F405
        "HOST": config("DB_HOST", default="db"),  # noqa: F405
        "PORT": config("DB_PORT", default="5432"),  # noqa: F405
        "CONN_MAX_AGE": 60,
        "CONN_HEALTH_CHECKS": True,
    }
}
