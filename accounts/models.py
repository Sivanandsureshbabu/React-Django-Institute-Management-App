from django.db import models
from django.contrib.auth.models import AbstractUser
from org.models import Org
from BaseFolder.models import AbstractModel

class Profile(AbstractUser, AbstractModel):
    """
    Custom user model extending Django's AbstractUser and AbstractModel.
    """
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('professor', 'Professor'),
        ('student', 'Student'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')

    cognito_id = models.UUIDField(unique=True, blank=True, null=True)
    password = models.CharField(max_length=200, blank=True, null=True)
    is_resigned = models.BooleanField(default=False)
    is_ad_created = models.BooleanField(default=False)
    inactive_from_date = models.DateField(blank=True, null=True)
    last_password_changed_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "CHA_Profile"

    def __str__(self):
        return self.username

    @property
    def id(self):
        # Provide an 'id' attribute for compatibility (returns your uuid primary key)
        return self.uuid

class Professor(AbstractModel):
    """
    Professor profile linked to custom Profile.
    """
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE)
    org = models.ForeignKey(Org, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=300, blank=True, default='')
    last_name = models.CharField(max_length=300, blank=True, default='')
    primary_email = models.EmailField(unique=True, max_length=300)
    secondary_email = models.EmailField(blank=True, null=True, max_length=300)
    mobile_num = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = "CHA_Professor"

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.primary_email}"

