from django.urls import include, path
from .views import productAPI

urlpatterns = [
    path("", productAPI.as_view()),
]