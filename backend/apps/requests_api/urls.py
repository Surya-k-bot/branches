from django.urls import path
from .views import DonationRequestCreateView, DonationRequestUpdateView, MyDonationRequestListView

urlpatterns = [
    path('request/', DonationRequestCreateView.as_view(), name='request-create'),
    path('request/my-requests/', MyDonationRequestListView.as_view(), name='my-requests'),
    path('request/update/', DonationRequestUpdateView.as_view(), name='request-update'),
]
