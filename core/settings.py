"""
Django settings for Ruan News Application.

This configuration:
- Uses MariaDB as the database.
- Integrates a custom user model with roles (Reader, Journalist, Editor).
- Enables login/logout views and templates under /accounts/.
- Sets up REST Framework for API development.
- Prints emails to the console for development safety.
"""

from pathlib import Path
import os
from dotenv import load_dotenv

# ----------------------------------------------------------
# Base Directory & Environment
# ----------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# ----------------------------------------------------------
# Security Settings
# ----------------------------------------------------------
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "replace-me-in-production")
DEBUG = True
ALLOWED_HOSTS = []

# ----------------------------------------------------------
# Installed Applications
# ----------------------------------------------------------
INSTALLED_APPS = [
    # Django Core Apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party Apps
    "rest_framework",

    # Local Apps
    "users.apps.UsersConfig",
    "news.apps.NewsConfig",
]

# ----------------------------------------------------------
# Middleware
# ----------------------------------------------------------
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ----------------------------------------------------------
# URL Configuration
# ----------------------------------------------------------
ROOT_URLCONF = "core.urls"

# ----------------------------------------------------------
# Templates Configuration
# ----------------------------------------------------------
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [os.path.join(BASE_DIR, "templates")],  # ✅ global /templates folder
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "core.wsgi.application"

# ----------------------------------------------------------
# Database Configuration (MariaDB as default, SQLite in Docker)
# ----------------------------------------------------------
# When USE_DOCKER=1 is set in the environment (inside the Docker container),
# the project will use a local SQLite database so the container can run on
# its own without a separate MariaDB server. Outside of Docker, the project
# uses MariaDB as required by the capstone brief.
USE_DOCKER = os.getenv("USE_DOCKER", "0") == "1"

if USE_DOCKER:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": os.getenv("DB_NAME", "news_app"),
            "USER": os.getenv("DB_USER", "news_user"),
            "PASSWORD": os.getenv("DB_PASSWORD", "Strong!Pass123"),
            "HOST": os.getenv("DB_HOST", "127.0.0.1"),
            "PORT": os.getenv("DB_PORT", "3306"),
            "OPTIONS": {
                "init_command": "SET sql_mode='STRICT_TRANS_TABLES'",
            },
        }
    }

# Allow CSRF requests from local development URLs
CSRF_TRUSTED_ORIGINS = [
    "http://127.0.0.1:8000/",
    "http://localhost:8000/",
]

# ----------------------------------------------------------
# Authentication & Authorization
# ----------------------------------------------------------
AUTH_USER_MODEL = "users.User"

LOGIN_URL = "/accounts/login/"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"

# ----------------------------------------------------------
# Password Validation
# ----------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ----------------------------------------------------------
# Internationalization
# ----------------------------------------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Africa/Johannesburg"
USE_I18N = True
USE_TZ = True

# ----------------------------------------------------------
# Static Files
# ----------------------------------------------------------
# Static files (CSS, JavaScript, Images)
# -------------------------------------
STATIC_URL = "static/"

# Tell Django to also look in the main /static folder (next to manage.py)
STATICFILES_DIRS = [BASE_DIR / "static"]

# Folder Django collects static files into (used for deployment)
STATIC_ROOT = BASE_DIR / "staticfiles"

# ----------------------------------------------------------
# Email Configuration (Console backend for development)
# ----------------------------------------------------------
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "no-reply@newsapp.local"

# ----------------------------------------------------------
# REST Framework Configuration
# ----------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
}

# ----------------------------------------------------------
# Default Primary Key Field Type
# ----------------------------------------------------------
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
