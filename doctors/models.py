from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Doctor(models.Model):
    SPECIALIZATION_CHOICES = [
        ('CARDIOLOGY', 'Cardiology'),
        ('DERMATOLOGY', 'Dermatology'),
        ('NEUROLOGY', 'Neurology'),
        ('ORTHOPEDICS', 'Orthopedics'),
        ('PEDIATRICS', 'Pediatrics'),
        ('PSYCHIATRY', 'Psychiatry'),
        ('RADIOLOGY', 'Radiology'),
        ('SURGERY', 'Surgery'),
        ('GYNECOLOGY', 'Gynecology'),
        ('GENERAL', 'General Medicine'),
        ('OTHER', 'Other'),
    ]

    name = models.CharField(max_length=255)
    specialization = models.CharField(max_length=20, choices=SPECIALIZATION_CHOICES)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    experience_years = models.PositiveIntegerField()
    qualification = models.CharField(max_length=255)
    hospital_clinic = models.CharField(max_length=255)
    address = models.TextField()
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctors')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Dr. {self.name} - {self.get_specialization_display()}"
