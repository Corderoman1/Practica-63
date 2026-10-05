from rest_framework import serializers
from .models import products_samples_rest

class products_samples_restSerializer(serializers.ModelSerializer):
    class Meta:
        model = products_samples_rest
        fields = '__all__'