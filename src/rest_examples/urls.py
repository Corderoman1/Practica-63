from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import TestViewSet

# router = DefaultRouter()
# router.register('', TestViewSet, basename='test')

urlpatterns = [
    path("v3/", TestViewSet.as_view(), name="test-viewset")
]