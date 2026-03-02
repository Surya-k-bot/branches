from rest_framework import generics, permissions, status
from rest_framework.response import Response

from apps.donations.models import FoodDonation
from apps.users.permissions import IsNGO
from .models import DonationRequest
from .serializers import DonationRequestSerializer, DonationRequestUpdateSerializer


class DonationRequestCreateView(generics.CreateAPIView):
    serializer_class = DonationRequestSerializer
    permission_classes = [permissions.IsAuthenticated, IsNGO]

    def create(self, request, *args, **kwargs):
        food_id = request.data.get('food')
        try:
            donation = FoodDonation.objects.get(id=food_id, status=FoodDonation.Status.AVAILABLE)
        except FoodDonation.DoesNotExist:
            return Response({'detail': 'Donation is unavailable.'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(ngo=request.user, food=donation)
        donation.status = FoodDonation.Status.ACCEPTED
        donation.save(update_fields=['status'])
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class MyDonationRequestListView(generics.ListAPIView):
    serializer_class = DonationRequestSerializer

    def get_queryset(self):
        user = self.request.user
        if user.role == 'NGO':
            return DonationRequest.objects.filter(ngo=user).select_related('food', 'ngo').order_by('-created_at')
        if user.role == 'DONOR':
            return DonationRequest.objects.filter(food__donor=user).select_related('food', 'ngo').order_by('-created_at')
        return DonationRequest.objects.select_related('food', 'ngo').order_by('-created_at')


class DonationRequestUpdateView(generics.UpdateAPIView):
    serializer_class = DonationRequestUpdateSerializer
    queryset = DonationRequest.objects.select_related('food').all()

    def patch(self, request, *args, **kwargs):
        request_id = request.data.get('id')
        try:
            donation_request = DonationRequest.objects.get(id=request_id)
        except DonationRequest.DoesNotExist:
            return Response({'detail': 'Request not found.'}, status=status.HTTP_404_NOT_FOUND)

        serializer = self.serializer_class(donation_request, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_request = serializer.save()

        if updated_request.status == DonationRequest.Status.COMPLETED:
            updated_request.food.status = FoodDonation.Status.COMPLETED
            updated_request.food.save(update_fields=['status'])

        return Response(serializer.data)
