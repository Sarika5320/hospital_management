from django.db import models
from django.conf import settings
from multiselectfield import MultiSelectField
from datetime import datetime
from decimal import Decimal

# Lazy import to avoid circular issues
from departments.models import Department

DAYS_OF_WEEK = [
    ('Mon', 'Monday'),
    ('Tue', 'Tuesday'),
    ('Wed', 'Wednesday'),
    ('Thu', 'Thursday'),
    ('Fri', 'Friday'),
    ('Sat', 'Saturday'),
    ('Sun', 'Sunday'),
]

TIME_SLOTS = [
    ('08-10', '08:00 AM – 10:00 AM'),
    ('10-12', '10:00 AM – 12:00 PM'),
    ('14-16', '02:00 PM – 04:00 PM'),
    ('16-18', '04:00 PM – 06:00 PM'),
    ('18-20', '06:00 PM – 08:00 PM'),
]


class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    department = models.ForeignKey(
        'departments.Department',
        on_delete=models.CASCADE,
        related_name='services'
    )
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    full_name = models.CharField(max_length=100)
    name = models.CharField(max_length=100, blank=True)  # ✅ Added for compatibility
    photo = models.ImageField(upload_to='doctors/photos/', blank=True, null=True)
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='doctors'
    )
    specialization = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField(default=0)
    experience = models.PositiveIntegerField(default=0)  # Added for compatibility
    fee = models.DecimalField(max_digits=6, decimal_places=2, default=Decimal('0.00'))   # ❌ float # ✅ Added for compatibility
    available_days = MultiSelectField(choices=DAYS_OF_WEEK, blank=True)
    available_time_slots = MultiSelectField(choices=TIME_SLOTS, blank=True)
    bio = models.TextField(blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.full_name} ({self.specialization})"

    def get_available_slots(self, selected_date=None):
        from appointments.models import Appointment

        if not selected_date:
            selected_date = datetime.today().date()

        weekday = selected_date.strftime('%a')  # e.g., 'Mon'
        if weekday not in self.available_days:
            return []

        available = list(self.available_time_slots)

        booked = Appointment.objects.filter(
            doctor=self,
            date=selected_date
        ).values_list('time', flat=True)

        return [slot for slot in available if slot not in booked]