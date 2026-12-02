"""
Django settings for config project.
"""

import os
from pathlib import Path


# Caminho base do projeto
BASE_DIR = Path(__file__).resolve().parent.parent


# Segurança
# Na Vercel, configure uma variável chamada SECRET_KEY.
# O valor abaixo é apenas um fallback para desenvolvimento local.
SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    'django-insecure-development-key-change-this'
)


# DEBUG será False na Vercel e True no ambiente local,
# a menos que a variável DEBUG seja definida manualmente.
DEBUG = os.environ.get(
    'DEBUG',
    'False' if os.environ.get('VERCEL') else 'True'
).lower() == 'true'


# Hosts permitidos
ALLOWED_HOSTS = [
    'localhost',
    '127.0.0.1',
    '.vercel.app',
]


# Domínios confiáveis para formulários e requisições POST
CSRF_TRUSTED_ORIGINS = [
    'https://*.vercel.app',
]


# Aplicações instaladas
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'django_filters',
    'drf_yasg',

    'core',
]


# Middlewares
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


# Templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',

        # Pasta global de templates
        'DIRS': [
            BASE_DIR / 'templates',
        ],

        'APP_DIRS': True,

        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.debug',
            ],
        },
    },
]


WSGI_APPLICATION = 'config.wsgi.application'


# Banco de dados
#
# Na Vercel, o Django utiliza automaticamente as variáveis
# POSTGRES_DATABASE, POSTGRES_USER, POSTGRES_PASSWORD e POSTGRES_HOST,
# criadas pela integração com o Neon.
#
# No Docker ou ambiente local, utiliza:
# DB_NAME, DB_USER, DB_PASS e DB_HOST.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',

        'NAME': os.environ.get(
            'POSTGRES_DATABASE',
            os.environ.get('DB_NAME', 'nome_do_banco')
        ),

        'USER': os.environ.get(
            'POSTGRES_USER',
            os.environ.get('DB_USER', 'postgres')
        ),

        'PASSWORD': os.environ.get(
            'POSTGRES_PASSWORD',
            os.environ.get('DB_PASS', 'postgres')
        ),

        'HOST': os.environ.get(
            'POSTGRES_HOST',
            os.environ.get('DB_HOST', 'db')
        ),

        'PORT': os.environ.get(
            'POSTGRES_PORT',
            os.environ.get('DB_PORT', '5432')
        ),

        'OPTIONS': {
            'sslmode': 'require'
        } if os.environ.get('POSTGRES_HOST') else {},
    }
}


# Validação de senhas
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': (
            'django.contrib.auth.password_validation.'
            'UserAttributeSimilarityValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation.'
            'MinimumLengthValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation.'
            'CommonPasswordValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation.'
            'NumericPasswordValidator'
        ),
    },
]


# Internacionalização
LANGUAGE_CODE = 'pt-br'

TIME_ZONE = 'America/Sao_Paulo'

USE_I18N = True

USE_TZ = True


# Arquivos estáticos
STATIC_URL = '/static/'

STATIC_ROOT = BASE_DIR / 'staticfiles'


# Tipo padrão de chave primária
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# Configurações de segurança para execução na Vercel
if os.environ.get('VERCEL'):
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True