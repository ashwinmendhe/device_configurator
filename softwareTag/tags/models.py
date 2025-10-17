from django.db import models
import uuid

class software_version(models.Model):
    # keep Django's default 'id' primary key
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    tenant_name = models.CharField(max_length=50, blank=True, null=True)
    location = models.CharField(max_length=50, blank=True, null=True)
    controller = models.CharField(max_length=50, blank=True, null=True)
    controller_id = models.CharField(max_length=50, blank=True, null=True)

    last_CE = models.CharField(max_length=50, blank=True, null=True)
    last_binary = models.CharField(max_length=50, blank=True, null=True)
    last_CE_timestamp = models.DateTimeField(blank=True, null=True)
    current_CE = models.CharField(max_length=50, blank=True, null=True)
    current_binary = models.CharField(max_length=50, blank=True, null=True)
    current_CE_timestamp = models.DateTimeField(blank=True, null=True)

    last_FE = models.CharField(max_length=50, blank=True, null=True)
    last_FE_timestamp = models.DateTimeField(blank=True, null=True)
    current_FE = models.CharField(max_length=50, blank=True, null=True)
    current_FE_timestamp = models.DateTimeField(blank=True, null=True)

    last_BE = models.CharField(max_length=50, blank=True, null=True)
    last_BE_timestamp = models.DateTimeField(blank=True, null=True)
    current_BE = models.CharField(max_length=50, blank=True, null=True)
    current_BE_timestamp = models.DateTimeField(blank=True, null=True)

    additional_field1 = models.CharField(max_length=50, blank=True, null=True)
    additional_field2 = models.CharField(max_length=50, blank=True, null=True)
    additional_field3 = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.tenant_name} - {self.location}"

    class Meta:
        db_table = "software_version"