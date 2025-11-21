from django.db import models
from BaseFolder.models import AbstractModel  # Import AbstractModel

class Transaction(AbstractModel):  # Inherit from AbstractModel
    student = models.ForeignKey('student.Student', on_delete=models.CASCADE)
    assignment = models.ForeignKey('assignment.Assignment', on_delete=models.CASCADE)
    marks = models.IntegerField()
