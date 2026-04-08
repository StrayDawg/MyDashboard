from pathlib import Path
import os

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "django-insecure-change-me")
DEBUG = os.getenv("DJANGO_DEBUG", "true").lower() == "true"
ALLOWED_HOSTS = [h.strip() for h in os.getenv("DJANGO_ALLOWED_HOSTS", "*").split(",") if h.strip()]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "dashboard",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "mydashboard.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "mydashboard.wsgi.application"
ASGI_APPLICATION = "mydashboard.asgi.application"

USE_MSSQL = os.getenv("USE_MSSQL", "false").lower() == "true"

if USE_MSSQL:
    DATABASES = {
        "default": {
            "ENGINE": "mssql",
            "NAME": os.getenv("MSSQL_DB", "TaskDb"),
            "USER": os.getenv("MSSQL_USER", "sa"),
            "PASSWORD": os.getenv("MSSQL_PASSWORD", "YourStrongPassword"),
            "HOST": os.getenv("MSSQL_HOST", "localhost"),
            "PORT": os.getenv("MSSQL_PORT", "1433"),
            "OPTIONS": {
                "driver": os.getenv("MSSQL_DRIVER", "ODBC Driver 18 for SQL Server"),
                "extra_params": os.getenv("MSSQL_EXTRA_PARAMS", "TrustServerCertificate=yes;"),
            },
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = "en-us"
TIME_ZONE = os.getenv("DJANGO_TIME_ZONE", "UTC")
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

TASK_EXECUTION_TABLE = os.getenv("TASK_EXECUTION_TABLE", "TaskExecution")
TASK_FETCH_LIMIT = int(os.getenv("TASK_FETCH_LIMIT", "100"))
LOG_DIRECTORY = os.getenv("LOG_DIRECTORY", str(BASE_DIR / "logs"))
LOG_FILE_GLOB = os.getenv("LOG_FILE_GLOB", "*.log")
LOG_TAIL_LINES = int(os.getenv("LOG_TAIL_LINES", "200"))
SYNCFUSION_LICENSE_KEY = os.getenv("SYNCFUSION_LICENSE_KEY", "")

LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "dashboard"
