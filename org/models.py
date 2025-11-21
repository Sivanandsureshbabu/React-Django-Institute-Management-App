from django.db import models
from BaseFolder.models import AbstractModel  # Import AbstractModel

class Org(AbstractModel):  # Inherit from AbstractModel
    name = models.CharField(max_length=100)
