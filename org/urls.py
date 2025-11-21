from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import OrgViewSet

router = DefaultRouter()
router.register(r'orgs', OrgViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

