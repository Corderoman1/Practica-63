from django.db import models
import math
import datetime
from django.conf import settings
from django.db.models import Count, Sum, Avg
from django.db.models.signals import post_save, pre_save
from django.urls import reverse
from django.utils import timezone


from accounts.models import User

class BillingProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    email = models.EmailField()
    active = models.BooleanField(default=True)
    update = models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    customer_id = models.CharField(max_length=120, blank=True, null=True)

    def __str__(self):
        return self.email



