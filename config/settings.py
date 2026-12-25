import os
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY=os.environ.get("DJANGO_SECRET_KEY","dev-only-change-me")
DEBUG=os.environ.get("DJANGO_DEBUG","1")=="1"
ALLOWED_HOSTS=os.environ.get("DJANGO_ALLOWED_HOSTS","*").split(",")
INSTALLED_APPS=["django.contrib.admin","django.contrib.auth","django.contrib.contenttypes","django.contrib.sessions","django.contrib.messages","django.contrib.staticfiles","rest_framework","rest_framework.authtoken","notes"]
MIDDLEWARE=["django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware","django.contrib.sessions.middleware.SessionMiddleware","django.middleware.common.CommonMiddleware","django.middleware.csrf.CsrfViewMiddleware","django.contrib.auth.middleware.AuthenticationMiddleware","django.contrib.messages.middleware.MessageMiddleware"]
ROOT_URLCONF="config.urls"
TEMPLATES=[{"BACKEND":"django.template.backends.django.DjangoTemplates","DIRS":[],"APP_DIRS":True,"OPTIONS":{"context_processors":["django.template.context_processors.request","django.contrib.auth.context_processors.auth","django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION="config.wsgi.application"
if os.environ.get("DB_ENGINE")=="mysql":
    DATABASES={"default":{"ENGINE":"django.db.backends.mysql","NAME":os.environ.get("DB_NAME","notes_db"),"USER":os.environ.get("DB_USER","root"),"PASSWORD":os.environ.get("DB_PASSWORD",""),"HOST":os.environ.get("DB_HOST","127.0.0.1"),"PORT":os.environ.get("DB_PORT","3306")}}
else:
    DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":BASE_DIR/"db.sqlite3"}}
AUTH_PASSWORD_VALIDATORS=[]
LANGUAGE_CODE="en-us";TIME_ZONE="Asia/Kolkata";USE_I18N=True;USE_TZ=True
STATIC_URL="static/";DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"
REST_FRAMEWORK={
 "DEFAULT_AUTHENTICATION_CLASSES":["rest_framework.authentication.TokenAuthentication","rest_framework.authentication.SessionAuthentication"],
 "DEFAULT_PERMISSION_CLASSES":["rest_framework.permissions.IsAuthenticated"],
 "DEFAULT_PAGINATION_CLASS":"rest_framework.pagination.PageNumberPagination",
 "PAGE_SIZE":10,
}

STATIC_ROOT = BASE_DIR / 'staticfiles'
