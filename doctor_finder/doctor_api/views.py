from django.db import transaction

from rest_framework import filters
from rest_framework import viewsets

from .models import Doctor
from .pagination import DoctorPagination
from .serializers import DoctorSerializer


class DoctorViewSet(viewsets.ModelViewSet):

    queryset = Doctor.objects.all()

    serializer_class = DoctorSerializer

    pagination_class = DoctorPagination

    filter_backends = [filters.OrderingFilter]

    ordering_fields = ['name', 'specialization']

    @transaction.atomic
    def perform_update(self, serializer):
        serializer.save()