from rest_framework import serializers
from .models import FoodDonation


class FoodDonationSerializer(serializers.ModelSerializer):
    donor_name = serializers.CharField(source='donor.name', read_only=True)
    donor_latitude = serializers.DecimalField(source='donor.latitude', max_digits=9, decimal_places=6, read_only=True)
    donor_longitude = serializers.DecimalField(source='donor.longitude', max_digits=9, decimal_places=6, read_only=True)

    class Meta:
        model = FoodDonation
        fields = [
            'id', 'donor', 'donor_name', 'food_type', 'quantity', 'cooked_time', 'expiry_time',
            'description', 'image_url', 'status', 'created_at', 'donor_latitude', 'donor_longitude'
        ]
        read_only_fields = ['id', 'donor', 'status', 'created_at']


class DonationStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodDonation
        fields = ['id', 'status']
