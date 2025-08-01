from rest_framework import serializers
from .models import Oquvmarkaz

class OquvmarkazSerializer(serializers.ModelSerializer):
    class Meta:
        model = Oquvmarkaz
        fields = "__all__"



