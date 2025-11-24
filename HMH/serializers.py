from rest_framework import serializers
from .models import*

class RoomSerializer(serializers.ModelSerializer):
    class Meta:   # M capital
        model = Room
        fields = '__all__'

class GuestSerializer(serializers.ModelSerializer):
    class Meta:   # M capital
        model = Guest
        fields = '__all__'
        extra_kwargs = {
            'phone': {'required': False, 'allow_null': True},
        }
class ReservationSerializer(serializers.ModelSerializer):
    class Meta:   # M capital
        model = Reservation
        fields = '__all__'