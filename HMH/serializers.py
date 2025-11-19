from rest_framework import serializers
from .models import Room
class Roomserializer(serializers.ModelSerializer):
    class meta:
      model=Room
      fields='__all__'