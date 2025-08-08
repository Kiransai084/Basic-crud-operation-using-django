from rest_framework import serializers
from .models import studentinformation

class Taskserializer(serializers.ModelSerializer):
    class Meta:
        model = studentinformation
        fields ='__all__'