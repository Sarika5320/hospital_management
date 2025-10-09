from django.db import models
from patients.models import Patient

class Appointment(models.Model):
    # Use string reference to avoid circular import
    doctor = models.ForeignKey('doctors.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    
    status = models.CharField(
        max_length=20,
        choices=[
            ('Scheduled', 'Scheduled'),
            ('Rescheduled', 'Rescheduled'),
            ('Cancelled', 'Cancelled')
        ],
        default='Scheduled'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('doctor', 'date', 'time')  # Prevent double-booking

    def __str__(self):
        return f"{self.patient} with {self.doctor} on {self.date} at {self.time}"