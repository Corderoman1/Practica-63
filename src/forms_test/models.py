from django.db import models

# Create your models here.
class product_model(models.Model):
    user = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=39.55)
