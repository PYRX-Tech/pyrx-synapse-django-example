import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "django-insecure-example-only"
DEBUG = True
ALLOWED_HOSTS = ["*"]
INSTALLED_APPS = ["tracking"]
ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

SYNAPSE_API_KEY = os.environ.get("SYNAPSE_API_KEY", "")
SYNAPSE_WORKSPACE_ID = os.environ.get("SYNAPSE_WORKSPACE_ID", "")
