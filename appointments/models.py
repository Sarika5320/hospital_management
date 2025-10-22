from django.db import models
from patients.models import Patient
from django.contrib.auth import get_user_model

User = get_user_model()

class Appointment(models.Model):
    doctor = models.ForeignKey('doctors.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    service = models.ForeignKey('doctors.Service', on_delete=models.SET_NULL, null=True, blank=True)

    date = models.DateField()
    time = models.TimeField()

    status = models.CharField(
        max_length=20,
        choices=[
            ('Scheduled', 'Scheduled'),
            ('Rescheduled', 'Rescheduled'),
            ('Cancelled', 'Cancelled'),
            ('Completed', 'Completed')
        ],
        default='Scheduled'
    )

    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='appointments_created')
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='appointments_updated')

    class Meta:
        unique_together = ('doctor', 'date', 'time')
        ordering = ['-date', '-time']

    def __str__(self):
        return f"{self.patient} with {self.doctor} on {self.date} at {self.time}"