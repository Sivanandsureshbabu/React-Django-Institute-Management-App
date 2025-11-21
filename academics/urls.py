from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CourseViewSet, SubjectViewSet, SemesterViewSet, TechnicalSkillViewSet
)

router = DefaultRouter()
router.register(r'courses', CourseViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'semesters', SemesterViewSet)
router.register(r'technicalskills', TechnicalSkillViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
