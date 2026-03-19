from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-$#uru^b$8r_e#&hr)nn4$$5ei!k&bk@p!vdwmrqvdmy)zkty*c'

INSTALLED_APPS = [
    "db",
]

# Database
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


USE_TZ = False

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
