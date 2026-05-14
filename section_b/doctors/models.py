from django.db import models


# Task 1: Doctor Model Definition
class Doctor(models.Model):
    name           = models.CharField(max_length=200)
    specialization = models.CharField(max_length=200)
    city           = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} – {self.specialization}"

    class Meta:
        ordering = ['name']
