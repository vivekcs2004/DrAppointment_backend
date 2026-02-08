from django.db import models
from django.contrib.auth.models import User

class Appointment(models.Model):

    patient_name = models.CharField(max_length=200)
    doctor_name = models.CharField(max_length=200)
    DEPARTMENT_CHOICES = [
        ('General', 'General'),
        ('Cardiology', 'Cardiology'),
        ('Orthopedics', 'Orthopedics'),
        ('Pediatrics', 'Pediatrics'),
        ('Dermatology', 'Dermatology'),
    ]

    department = models.CharField(max_length=20,choices=DEPARTMENT_CHOICES)

    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    STATUS_CHOICES = [
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='Scheduled')

    owner = models.ForeignKey(User,on_delete=models.CASCADE)

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.patient_name
