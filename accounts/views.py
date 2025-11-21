from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from accounts.permissions import IsAdmin, IsProfessor, IsStudent
from .models import Professor, Profile
from .serializers import ProfessorSerializer, ProfileSerializer, CustomTokenObtainPairSerializer

# Custom JWT login view
from rest_framework_simplejwt.views import TokenObtainPairView

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class ProfessorViewSet(viewsets.ModelViewSet):
    queryset = Professor.objects.all().order_by('-created_at')
    serializer_class = ProfessorSerializer
    lookup_field = 'uuid'
    permission_classes = [IsAuthenticated, IsProfessor]  # Only allow logged-in professors

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all().order_by('-created_at')
    serializer_class = ProfileSerializer
    lookup_field = 'uuid'
    permission_classes = [IsAuthenticated, IsAdmin]  # Only allow admin to view/manage profiles
