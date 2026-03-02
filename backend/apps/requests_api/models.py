from django.db import models


class DonationRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        REJECTED = 'REJECTED', 'Rejected'
        COMPLETED = 'COMPLETED', 'Completed'

    food = models.ForeignKey('donations.FoodDonation', on_delete=models.CASCADE, related_name='requests')
    ngo = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='donation_requests')
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    pickup_time = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('food', 'ngo')

    def __str__(self):
        return f'Request {self.id} - {self.status}'
