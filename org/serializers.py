from rest_framework import serializers
from .models import  Org

class OrgSerializer(serializers.ModelSerializer):
    class Meta:
        Model = Org
        fields = '__all__'