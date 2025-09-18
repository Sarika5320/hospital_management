from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    dob = models.DateField()
    gender = models.CharField(max_length=20, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=50, default='Unknown')
    state = models.CharField(max_length=50, default='Unknown')
    pin_code = models.CharField(max_length=20, default='000000')
    country = models.CharField(max_length=50, default='India')
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.name
