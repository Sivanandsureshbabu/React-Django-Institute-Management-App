from rest_framework import serializers
from .models import Assignment  # replace with your model name, e.g., Assignment

class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'  # or list fields if you want specific ones
