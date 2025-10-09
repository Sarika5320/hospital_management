from django.db import models
from django.conf import settings
from django.urls import reverse

class Patient(models.Model):
    # Link to the custom user (email is stored there)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # Personal details
    name = models.CharField(max_length=100)
    dob = models.DateField()
    gender = models.CharField(
        max_length=20,
        choices=[
            ('Male', 'Male'),
            ('Female', 'Female'),
            ('Other', 'Other')
        ]
    )
    phone = models.CharField(max_length=15)
    address = models.TextField()

    # Location details
    city = models.CharField(max_length=50, default='Unknown')
    state = models.CharField(max_length=50, default='Unknown')
    pin_code = models.CharField(max_length=20, default='000000')
    country = models.CharField(max_length=50, default='India')

    # Timestamp
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
        ordering = ['-created_at']

    def __str__(self):
        # Show name and linked email for clarity
        return f"{self.name} ({self.user.email})"

    def get_absolute_url(self):
        return reverse('patients:profile', args=[self.pk])