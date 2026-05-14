from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    """
    Serializer for Doctor model.
    Handles JSON conversion and validation (Section C - Point 1).
    """

    class Meta:
        model  = Doctor
        fields = [
            'id', 'name', 'specialization', 'city',
            'experience_years', 'phone', 'email',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    # ── Field-level validations ───────────────────────────────────────────────

    def validate_name(self, value):
        """Name must not contain digits."""
        if any(char.isdigit() for char in value):
            raise serializers.ValidationError(
                "Doctor name must not contain numbers."
            )
        if len(value.strip()) < 2:
            raise serializers.ValidationError(
                "Name is too short."
            )
        return value.strip().title()

    def validate_city(self, value):
        """City must be at least 2 characters."""
        if len(value.strip()) < 2:
            raise serializers.ValidationError("City name is too short.")
        return value.strip().title()

    def validate_experience_years(self, value):
        """Experience cannot be negative or unrealistically high."""
        if value < 0:
            raise serializers.ValidationError(
                "Experience years cannot be negative."
            )
        if value > 70:
            raise serializers.ValidationError(
                "Experience years seems unrealistic (max 70)."
            )
        return value

    def validate_phone(self, value):
        """Basic phone number validation."""
        if value:
            digits = ''.join(filter(str.isdigit, value))
            if len(digits) < 10:
                raise serializers.ValidationError(
                    "Phone number must have at least 10 digits."
                )
        return value

    # ── Cross-field validation ────────────────────────────────────────────────

    def validate(self, data):
        """Ensure at least one contact field is provided."""
        if not data.get('phone') and not data.get('email'):
            raise serializers.ValidationError(
                "At least one contact detail (phone or email) must be provided."
            )
        return data


class DoctorListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for list views (less data = faster response).
    """
    class Meta:
        model  = Doctor
        fields = ['id', 'name', 'specialization', 'city', 'experience_years']
