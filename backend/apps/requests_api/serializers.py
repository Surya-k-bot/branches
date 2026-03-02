from rest_framework import serializers
from .models import DonationRequest


class DonationRequestSerializer(serializers.ModelSerializer):
    ngo_name = serializers.CharField(source='ngo.name', read_only=True)

    class Meta:
        model = DonationRequest
        fields = ['id', 'food', 'ngo', 'ngo_name', 'status', 'pickup_time', 'created_at']
        read_only_fields = ['id', 'ngo', 'status', 'created_at']


class DonationRequestUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonationRequest
        fields = ['id', 'status', 'pickup_time']
