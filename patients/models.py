from django.db import models
from django.conf import settings
from django.urls import reverse
from datetime import date
from departments.models import Department  # Optional: if department is linked

class Patient(models.Model):
    # Link to the custom user (email is stored there)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    # Personal details
    full_name = models.CharField(max_length=100)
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

    # Optional department link
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def age(self):
        if self.dob:
            today = date.today()
            return today.year - self.dob.year - ((today.month, today.day) < (self.dob.month, self.dob.day))
        return None

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} ({self.user.email if self.user else 'No Email'})"

    def get_absolute_url(self):
        return reverse('patients:profile', args=[self.pk])