"""
MVS (Minimalist Viable Settings) for running the tests.
"""

from importlib.util import find_spec

INSTALLED_APPS = (
    "crispy_forms",
    "tbxforms",
)

ROOT_URLCONF = "tests.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {},
    },
]

CRISPY_ALLOWED_TEMPLATE_PACKS = ("tbxforms",)

CRISPY_TEMPLATE_PACK = "tbxforms"

CRISPY_FAIL_SILENTLY = False

# Only the tox environments with a "wt" factor install Wagtail
if find_spec("wagtail"):
    INSTALLED_APPS += (
        "django.contrib.contenttypes",
        "django.contrib.auth",
        "wagtail",
        "wagtail.contrib.forms",
    )
    STATIC_URL = "/static/"
