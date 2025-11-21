from rest_framework import viewsets
from .models import Course, Subject, Semester, TechnicalSkill
from .serializers import (
    CourseSerializer, SubjectSerializer, SemesterSerializer, TechnicalSkillSerializer
)

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().order_by('-created_at')
    serializer_class = CourseSerializer
    lookup_field = 'uuid'

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all().order_by('-created_at')
    serializer_class = SubjectSerializer
    lookup_field = 'uuid'

class SemesterViewSet(viewsets.ModelViewSet):
    queryset = Semester.objects.all().order_by('-created_at')
    serializer_class = SemesterSerializer
    lookup_field = 'uuid'

class TechnicalSkillViewSet(viewsets.ModelViewSet):
    queryset = TechnicalSkill.objects.all().order_by('-created_at')
    serializer_class = TechnicalSkillSerializer
    lookup_field = 'uuid'
