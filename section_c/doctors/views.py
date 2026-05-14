from django.db import transaction
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import LimitOffsetPagination

from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer


# ── Section C Point 2: LimitOffsetPagination ─────────────────────────────────
class DoctorPagination(LimitOffsetPagination):
    """
    LimitOffsetPagination – allows clients to control exactly how many
    records they want and where to start.

    Usage:
      ?limit=10&offset=0   → first 10 records
      ?limit=10&offset=10  → next 10 records
      ?limit=5&offset=20   → 5 records starting from record 21
    """
    default_limit = 10
    max_limit     = 100


# ── Section C Point 1: Doctor Profile CRUD ViewSet ───────────────────────────
class DoctorViewSet(viewsets.ModelViewSet):
    """
    Production-ready Doctor Finder REST API ViewSet.

    Auto-generated endpoints (via DefaultRouter):
      GET    /api/doctors/            → list()           (paginated + ordered)
      POST   /api/doctors/            → create()         (201 Created, atomic)
      GET    /api/doctors/{id}/       → retrieve()
      PUT    /api/doctors/{id}/       → update()         (atomic)
      PATCH  /api/doctors/{id}/       → partial_update() (atomic)
      DELETE /api/doctors/{id}/       → destroy()

    Custom endpoints:
      GET    /api/doctors/by_city/    → filter by city
      GET    /api/doctors/stats/      → summary statistics

    Query Parameters (Section C Point 2 – Ordering):
      ?limit=10&offset=0              → pagination
      ?ordering=name                  → sort ascending by name
      ?ordering=-specialization       → sort descending by specialization
      ?search=cardio                  → search across name/specialization/city
    """
    queryset         = Doctor.objects.all()
    serializer_class = DoctorSerializer
    pagination_class = DoctorPagination

    # Section C Point 2: OrderingFilter + SearchFilter
    filter_backends  = [filters.OrderingFilter, filters.SearchFilter]
    ordering_fields  = ['name', 'specialization', 'city', 'experience_years', 'created_at']
    search_fields    = ['name', 'specialization', 'city']
    ordering         = ['name']   # default ordering

    def get_serializer_class(self):
        """Use lightweight serializer for list view."""
        if self.action == 'list':
            return DoctorListSerializer
        return DoctorSerializer

    # ── Section C Point 3: Atomic Transactions ────────────────────────────────

    def perform_create(self, serializer):
        """
        Atomic create: if any part fails, entire operation rolls back.
        Returns 201 Created on success.
        """
        with transaction.atomic():
            serializer.save()

    def perform_update(self, serializer):
        """
        Atomic update: if profile update fails midway,
        the entire DB operation rolls back — no partial/corrupt data.
        """
        with transaction.atomic():
            serializer.save()

    def destroy(self, request, *args, **kwargs):
        """Atomic delete with custom success message."""
        with transaction.atomic():
            instance = self.get_object()
            name = instance.name
            self.perform_destroy(instance)
        return Response(
            {"message": f"Dr. {name} has been deleted successfully."},
            status=status.HTTP_200_OK
        )

    # ── Custom Action: Filter by City ─────────────────────────────────────────
    @action(detail=False, methods=['get'], url_path='by_city')
    def by_city(self, request):
        """
        GET /api/doctors/by_city/?city=Ahmedabad
        Returns paginated + ordered list of doctors in a specific city.
        """
        city = request.query_params.get('city', None)
        if not city:
            return Response(
                {"error": "Please provide a 'city' query parameter. e.g. ?city=Ahmedabad"},
                status=status.HTTP_400_BAD_REQUEST
            )

        doctors = Doctor.objects.filter(city__icontains=city).order_by('name')

        # Apply pagination
        page = self.paginate_queryset(doctors)
        if page is not None:
            serializer = DoctorListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = DoctorListSerializer(doctors, many=True)
        return Response(serializer.data)

    # ── Custom Action: Summary Stats ──────────────────────────────────────────
    @action(detail=False, methods=['get'], url_path='stats')
    def stats(self, request):
        """
        GET /api/doctors/stats/
        Returns summary statistics about the doctor database.
        """
        from django.db.models import Count, Avg

        total = Doctor.objects.count()
        by_specialization = (
            Doctor.objects
            .values('specialization')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        by_city = (
            Doctor.objects
            .values('city')
            .annotate(count=Count('id'))
            .order_by('-count')[:5]
        )
        avg_experience = Doctor.objects.aggregate(
            avg=Avg('experience_years')
        )['avg'] or 0

        return Response({
            "total_doctors":        total,
            "average_experience":   round(avg_experience, 1),
            "by_specialization":    list(by_specialization),
            "top_5_cities":         list(by_city),
        })
