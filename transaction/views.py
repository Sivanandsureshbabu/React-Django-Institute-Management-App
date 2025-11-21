from rest_framework import viewsets
from .models import Transaction
from .serializers import TransactionSerializer

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all().order_by('-created_at')  #  safe ordering
    serializer_class = TransactionSerializer
    lookup_field = 'uuid'  #  use uuid for lookups
