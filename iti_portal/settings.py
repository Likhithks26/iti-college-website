import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# SECURITY WARNING: keep the secret key used in production secret!
# Using a dummy key for local dev, replace with os.environ.get('SECRET_KEY') for production
SECRET_KEY = 'django-insecure-your-dummy-secret-key-for-local-development'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# FIX for DisallowedHost error: This allows 127.0.0.1:8000
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '127.0.0.1:8000']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Your custom apps
    'core.apps.CoreConfig',
    'courses.apps.CoursesConfig',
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

ROOT_URLCONF = 'iti_portal.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # ADDED DIRS: This tells Django to look in a 'templates' folder at the project root
        'DIRS': [BASE_DIR / 'templates'], 
        # FIX for TemplateDoesNotExist: enables app-level template discovery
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

WSGI_APPLICATION = 'iti_portal.wsgi.application'


# Database
# Using default SQLite for local development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    { 'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator', },
    { 'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', },
    { 'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator', },
    { 'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator', },
]


# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)

# The URL prefix for static files (e.g., http://127.0.0.1:8000/static/css/styles.css)
STATIC_URL = 'static/'

# The absolute path to the directory where collectstatic will gather static files for deployment
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Additional locations of static files (where your Tailwind output files are located)
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Media files (for uploaded files like staff photos, documents)
# You need this for the FileField and ImageField models you defined.
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'