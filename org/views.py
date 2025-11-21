from rest_framework import viewsets
from .models import Org
from .serializers import OrgSerializer

class OrgViewSet(viewsets.ModelViewSet):
    queryset = Org.objects.all().order_by('-created_at')  #  Safe ordering
    serializer_class = OrgSerializer
    lookup_field = 'uuid'  # Use uuid instead of id
