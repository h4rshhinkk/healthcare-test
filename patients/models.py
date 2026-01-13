from django.db import models

# Create your models here.

class PatientRecord(models.Model):
    patient_id = models.CharField(max_length=100, unique=True)
    full_name = models.CharField(max_length=255)
    gender = models.CharField(max_length=20)
    birth_date = models.DateField()

    ssn_encrypted = models.BinaryField(null=True, blank=True)
    passport_encrypted = models.BinaryField(null=True, blank=True)

    raw_payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_id
    
class AccessLog(models.Model):
    patient = models.ForeignKey(PatientRecord, on_delete=models.CASCADE)
    accessed_by = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    accessed_at = models.DateTimeField(auto_now_add=True)