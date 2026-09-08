from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from .views import createAccount

urlpatterns = [
    path("create-account/", createAccount, name="create_account"),
]