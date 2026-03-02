from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class FoodDonation(models.Model):
    class FoodType(models.TextChoices):
        VEG = 'VEG', 'Veg'
        NON_VEG = 'NON_VEG', 'Non-Veg'

    class Status(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        PICKED = 'PICKED', 'Picked'
        COMPLETED = 'COMPLETED', 'Completed'

    donor = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='donations')
    food_type = models.CharField(max_length=10, choices=FoodType.choices)
    quantity = models.PositiveIntegerField(help_text='Number of people that can be served')
    cooked_time = models.DateTimeField()
    expiry_time = models.DateTimeField()
    description = models.TextField()
    image_url = models.URLField(blank=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.AVAILABLE)
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.expiry_time <= self.cooked_time:
            raise ValidationError('Expiry must be after cooked time.')
        if self.expiry_time <= timezone.now():
            raise ValidationError('Cannot create donation with already expired food.')

    def __str__(self):
        return f'{self.id} - {self.food_type} - {self.status}'
