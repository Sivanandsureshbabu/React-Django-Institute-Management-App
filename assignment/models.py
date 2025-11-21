from django.db import models
from academics.models import Course, Subject
from BaseFolder.models import AbstractModel  # Import AbstractModel

class Assignment(AbstractModel):  # Inherit from AbstractModel
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()
