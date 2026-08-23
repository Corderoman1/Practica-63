from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from .views import SalesView, SalesAjaxView

urlpatterns = [
    path("sales/", SalesView.as_view(), name="sales"),
    path("sales/graph/", SalesAjaxView.as_view(), name="sales_graph")
]