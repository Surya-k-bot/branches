from math import radians, cos, sin, asin, sqrt
from rest_framework import generics, permissions, status
from rest_framework.response import Response

from apps.users.permissions import IsDonor
from .models import FoodDonation
from .serializers import DonationStatusUpdateSerializer, FoodDonationSerializer


def haversine_distance(lat1, lon1, lat2, lon2):
    if None in [lat1, lon1, lat2, lon2]:
        return float('inf')
    lon1, lat1, lon2, lat2 = map(radians, [float(lon1), float(lat1), float(lon2), float(lat2)])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return 6371 * c


class DonationCreateView(generics.CreateAPIView):
    serializer_class = FoodDonationSerializer
    permission_classes = [permissions.IsAuthenticated, IsDonor]

    def perform_create(self, serializer):
        serializer.save(donor=self.request.user)


class DonationListView(generics.ListAPIView):
    serializer_class = FoodDonationSerializer

    def get_queryset(self):
        queryset = FoodDonation.objects.select_related('donor').order_by('-created_at')
        user = self.request.user
        if user.role == 'DONOR':
            return queryset.filter(donor=user)
        if user.role == 'NGO':
            max_km = float(self.request.query_params.get('radius_km', 25))
            nearby_ids = [
                donation.id
                for donation in queryset.filter(status=FoodDonation.Status.AVAILABLE)
                if haversine_distance(user.latitude, user.longitude, donation.donor.latitude, donation.donor.longitude) <= max_km
            ]
            return queryset.filter(id__in=nearby_ids)
        return queryset


class DonationDetailView(generics.RetrieveAPIView):
    serializer_class = FoodDonationSerializer
    queryset = FoodDonation.objects.select_related('donor').all()


class DonationStatusUpdateView(generics.UpdateAPIView):
    serializer_class = DonationStatusUpdateSerializer
    queryset = FoodDonation.objects.all()

    def patch(self, request, *args, **kwargs):
        donation_id = request.data.get('id')
        try:
            donation = FoodDonation.objects.get(id=donation_id)
        except FoodDonation.DoesNotExist:
            return Response({'detail': 'Donation not found.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.serializer_class(donation, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
