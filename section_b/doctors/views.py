from django.db import transaction
from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination

from .models import Doctor
from .serializers import DoctorSerializer


# ── Task 3: Pagination ────────────────────────────────────────────────────────
class DoctorPagination(PageNumberPagination):
    """
    PageNumberPagination:
      ?page=1  → first page
      ?page=2  → second page
    PAGE_SIZE controls how many records per page.
    """
    page_size            = 5
    page_size_query_param = 'page_size'   # allow client to override: ?page_size=10
    max_page_size        = 50


# ── Task 2: CRUD with ModelViewSet ───────────────────────────────────────────
class DoctorViewSet(viewsets.ModelViewSet):
    """
    Auto-generates the following endpoints via DefaultRouter:

      GET    /api/doctors/         -> list()     (paginated)
      POST   /api/doctors/         -> create()   (returns 201 Created)
      GET    /api/doctors/{id}/    -> retrieve()
      PUT    /api/doctors/{id}/    -> update()
      PATCH  /api/doctors/{id}/    -> partial_update()
      DELETE /api/doctors/{id}/    -> destroy()

    Extra query params:
      ?search=<term>               -> search name/specialization/city
      ?ordering=name               -> order ascending by name
      ?ordering=-specialization    -> order descending by specialization
    """
    queryset         = Doctor.objects.all()
    serializer_class = DoctorSerializer
    pagination_class = DoctorPagination

    filter_backends  = [filters.SearchFilter, filters.OrderingFilter]
    search_fields    = ['name', 'specialization', 'city']
    ordering_fields  = ['name', 'specialization', 'city']
    ordering         = ['name']   # default ordering

    # ── Task 4: Atomic Transaction for Creation ───────────────────────────────
    def perform_create(self, serializer):
        """
        Override perform_create to wrap serializer.save() inside
        transaction.atomic(). If any part of the creation fails,
        the entire operation is rolled back — no orphan records.
        """
        with transaction.atomic():
            serializer.save()

    # Also apply atomic on updates for data safety
    def perform_update(self, serializer):
        with transaction.atomic():
            serializer.save()
