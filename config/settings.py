"""
Student Portal - sozlamalar.

Barcha auth sozlamalari bajarilgan: AUTH_USER_MODEL (QADAM 1),
LOGIN_URL / LOGIN_REDIRECT_URL / LOGOUT_REDIRECT_URL (QADAM 5),
EMAIL_BACKEND (QADAM 10).
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# XAVFSIZLIK (TZ 10): bu kalit GitHubga chiqmasin, production'da almashtiring.
SECRET_KEY = 'django-insecure-student-portal-o-quv-kaliti'

# DEBUG faqat development uchun True (TZ 10).
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',

    # Bizning ilovalar:
    'accounts',
    'courses',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ============================================================
#  AUTH SOZLAMALARI — bajarilgan (README'dagi QADAM raqamlari bilan)
# ============================================================

# QADAM 1 - bajarildi: Custom User Model ulandi.
AUTH_USER_MODEL = 'accounts.CustomUser'

# QADAM 5 - bajarildi: Login/Logout yo'naltirishlari (TZ 3-bo'lim).
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'profile'
LOGOUT_REDIRECT_URL = 'login'

# QADAM 10 - bajarildi: password reset xati konsolga chiqadi (TZ 7-bo'lim).
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# ===== MEDIA (foydalanuvchi yuklaydigan fayllar: avatar va h.k.) =====
# [Custom User kengaytmasi darsi - bajarildi]
MEDIA_URL = '/media/'                 # brauzerda /media/... manzili
MEDIA_ROOT = BASE_DIR / 'media'       # kompyuterda media/ papkasi
