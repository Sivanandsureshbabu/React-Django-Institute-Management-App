from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by('-created_at')  # safe ordering
    serializer_class = StudentSerializer
    lookup_field = 'uuid'  #  tells DRF to use uuid instead of id
