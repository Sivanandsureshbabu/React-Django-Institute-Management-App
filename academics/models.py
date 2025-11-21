from django.db import models
from org.models import Org
from BaseFolder.models import AbstractModel  # Import the base class


class Course(AbstractModel):
    org = models.ForeignKey(Org, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.org})"


class Semester(AbstractModel):
    name = models.CharField(max_length=100)
    # You can relate Semester to Course if needed, like:
    # course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name


class Subject(AbstractModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    # You can relate Subject to Semester if needed.

    def __str__(self):
        return f"{self.name} ({self.course.name})"


class TechnicalSkill(AbstractModel):
    name = models.CharField(max_length=100)
    # Link to Profile, Student, or Subject, etc. if needed:
    # owner = models.ForeignKey('accounts.Profile', on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name
