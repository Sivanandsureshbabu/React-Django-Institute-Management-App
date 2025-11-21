from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProfessorViewSet, ProfileViewSet

router = DefaultRouter()
router.register(r'professors', ProfessorViewSet)   # /professors/ endpoint
router.register(r'profiles', ProfileViewSet)       # /profiles/ endpoint

urlpatterns = [
    path('', include(router.urls)),
]
