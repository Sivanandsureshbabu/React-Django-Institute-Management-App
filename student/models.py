from django.db import models
from BaseFolder.models import AbstractModel  # Import AbstractModel

class Student(AbstractModel):  # Inherit from AbstractModel
    name = models.CharField(max_length=100)  # example field
    roll_number = models.CharField(max_length=20)
    # add more fields as needed

    def __str__(self):
        return self.name
