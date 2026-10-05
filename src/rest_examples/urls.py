from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import TestViewSet

router = DefaultRouter()
router.register('test_viewsets', TestViewSet, basename='test')

urlpatterns = [
    path("v3/", include(router.urls)),
]