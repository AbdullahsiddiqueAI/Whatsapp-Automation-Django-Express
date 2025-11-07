from django.db import models


class RishtaProfile(models.Model):
    gender = models.CharField(max_length=20, null=True, blank=True)
    name = models.CharField(max_length=100, null=True, blank=True)
    age = models.CharField(max_length=10, null=True, blank=True)
    marital_status = models.CharField(max_length=50, null=True, blank=True)
    height = models.CharField(max_length=20, null=True, blank=True)
    caste = models.CharField(max_length=100, null=True, blank=True)
    education = models.TextField(null=True, blank=True)
    job = models.TextField(null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    sect = models.CharField(max_length=100, null=True, blank=True)
    family_info = models.TextField(null=True, blank=True)
    requirements = models.TextField(null=True, blank=True)
    phone = models.CharField(max_length=100, null=True, blank=True)
    full_text = models.TextField(null=True, blank=True)
    processed = models.BooleanField(default=False, help_text="Mark if profile has been reviewed/processed")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Rishta Profile"
        verbose_name_plural = "Rishta Profiles"
    
    def __str__(self):
        return f"{self.name or 'Unknown'} - {self.gender or 'Unknown'} ({self.age or 'Unknown'} years)"
    
    @property
    def has_contact_info(self):
        """Check if profile has contact information"""
        return bool(self.phone)
    
    @property
    def is_complete(self):
        """Check if profile has essential information"""
        essential_fields = ['name', 'gender', 'age']
        return all(getattr(self, field) for field in essential_fields)
