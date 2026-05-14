from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Doctor
        fields = ['id', 'name', 'specialization', 'city']

    # Custom field-level validation: name must not contain digits
    def validate_name(self, value):
        if any(char.isdigit() for char in value):
            raise serializers.ValidationError("Doctor name must not contain numbers.")
        return value

    # Custom field-level validation: city must be at least 2 chars
    def validate_city(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("City name is too short.")
        return value.strip().title()
