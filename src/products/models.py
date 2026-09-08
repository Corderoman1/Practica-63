from django.db import models
import math
import datetime
from django.conf import settings
from django.db.models import Count, Sum, Avg
from django.db.models.signals import post_save, pre_save
from django.urls import reverse
from django.utils import timezone
import os

User = settings.AUTH_USER_MODEL


def upload_image_path(instance, filepath):
    base_name = os.path.basename(filepath)
    name, ext = os.path.splitext(base_name)
    return f"products/{name}{ext}"

class Product(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(decimal_places=2, max_digits=20, default=39.45)
    image = models.ImageField(upload_to=upload_image_path, null=True, blank=True)
    featured = models.BooleanField(default=False)
    active = models.BooleanField(default=True)
    timestamp = models.DateTimeField(auto_now_add=True) 
    is_digital = models.BooleanField(default=False)

    def __str__(self):
        return self.title
