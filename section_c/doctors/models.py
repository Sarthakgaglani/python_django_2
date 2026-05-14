from django.db import models


class Doctor(models.Model):
    """
    Doctor model for the Doctor Finder REST API.
    Stores core profile information for medical professionals.
    """
    SPECIALIZATION_CHOICES = [
        ('Cardiology',    'Cardiology'),
        ('Neurology',     'Neurology'),
        ('Orthopedics',   'Orthopedics'),
        ('Dermatology',   'Dermatology'),
        ('Pediatrics',    'Pediatrics'),
        ('Gynecology',    'Gynecology'),
        ('ENT',           'ENT'),
        ('Ophthalmology', 'Ophthalmology'),
        ('Psychiatry',    'Psychiatry'),
        ('General',       'General Physician'),
        ('Other',         'Other'),
    ]

    name             = models.CharField(max_length=200)
    specialization   = models.CharField(max_length=200, choices=SPECIALIZATION_CHOICES)
    city             = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField(default=0)
    phone            = models.CharField(max_length=15, blank=True, null=True)
    email            = models.EmailField(blank=True, null=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization}) – {self.city}"

    class Meta:
        ordering = ['name']
        verbose_name        = 'Doctor'
        verbose_name_plural = 'Doctors'
