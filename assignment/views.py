from rest_framework import viewsets
from .models import Assignment
from .serializers import AssignmentSerializer

class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all().order_by('-created_at')  #  safe ordering
    serializer_class = AssignmentSerializer
    lookup_field = 'uuid'  #  makes DRF use uuid instead of id
