from django.urls import path
from .views import DonationCreateView, DonationDetailView, DonationListView, DonationStatusUpdateView

urlpatterns = [
    path('donations/create/', DonationCreateView.as_view(), name='donation-create'),
    path('donations/', DonationListView.as_view(), name='donation-list'),
    path('donations/<int:pk>/', DonationDetailView.as_view(), name='donation-detail'),
    path('donations/update-status/', DonationStatusUpdateView.as_view(), name='donation-update-status'),
]
