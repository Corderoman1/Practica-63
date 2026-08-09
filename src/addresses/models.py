from django.db import models
from django.urls import reverse
from billing.models import BillingProfile

ADDRESS_TYPE = (
    ('billing', 'Billing'),
    ('shipping', 'Shipping'),
)

class Address(models.Model):
    billing_profile = models.ForeignKey(BillingProfile, on_delete=models.CASCADE)
    name = models.CharField(max_length=120, blank=True, null=True, help_text='Nombre de la persona que recibirá el pedido')
    nickname = models.CharField(max_length=120, blank=True, null=True, help_text='Nombre interno de la persona que recibirá el pedido')
    address_type = models.CharField(max_length=120, choices=ADDRESS_TYPE)
    address_line_1 = models.CharField(max_length=120)
    address_line_2 = models.CharField(max_length=120, blank=True, null=True)
    city = models.CharField(max_length=120)
    country = models.CharField(max_length=120, default='Mexico')
    state = models.CharField(max_length=120)
    postal_code = models.CharField(max_length=120)

    def __str__(self):
        if self.nickname:
            return str(self.nickname)
        return str(self.address_line_1)

    def get_absolute_url(self):
        return reverse("addresses-update", kwargs={"pk": self.pk})

    def get_short_address(self):
        for_name = self.name
        if self.nickname:
            for_name = f"{self.nickname} | {self.name}"

        return f"{for_name} | {self.address_line_1} | {self.city} | {self.state} | {self.country}"

    def get_address(self):
        return f"{self.address_line_1} | {self.address_line_2} | {self.city} | {self.state} | {self.country} | {self.postal_code}"