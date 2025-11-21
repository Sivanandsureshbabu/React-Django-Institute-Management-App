import json
import uuid
from django.conf import settings
from django.core import serializers
from django.db import models
# from django.contrib.postgres.fields import JSONField  # Uncomment/use if needed later

# Do not import HistoricalRecords unless you have the correct compatible version installed!
# from simple_history.models import HistoricalRecords

class PrimaryAuditModel(models.Model):
    """Primary Key as uuid4."""
    uuid = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)

    class Meta:
        abstract = True

    def to_json(self, fields=None):
        data = json.loads(serializers.serialize("json", (self,)))[0]
        clean_data = {}
        if fields:
            for k, v in data["fields"].items():
                if k in fields:
                    clean_data[k] = v
        else:
            clean_data = data.pop('fields')
        record_id = data.pop('pk')
        clean_data['id'] = record_id
        clean_data['uuid'] = record_id
        clean_data.pop('created_by', None)
        clean_data.pop('modified_by', None)
        return clean_data

class TimeAuditModel(models.Model):
    """Created and Modified times."""
    created_at = models.DateTimeField(verbose_name='Created At', auto_now_add=True)
    modified_at = models.DateTimeField(verbose_name='Modified At', auto_now=True)

    class Meta:
        abstract = True

class UserAuditModel(models.Model):
    """Creator and Modifier user account from admin."""
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name='created_%(class)s_set',
        on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name="Created By"
    )
    modified_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, related_name='updated_%(class)s_set',
        on_delete=models.SET_NULL, null=True, blank=True,
        verbose_name="Modified By"
    )

    class Meta:
        abstract = True

class AbstractModel(PrimaryAuditModel, TimeAuditModel, UserAuditModel):
    # history = HistoricalRecords(inherit=True)  # Uncomment only if django-simple-history version matches your Django version
    # objects = CopyManager()                    # Uncomment/use if you install postgres_copy

    class Meta:
        abstract = True
        ordering = ['-created_at']
