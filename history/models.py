
from django.db import models

class Education(models.Model):
    degree = models.CharField(max_length=255)
    institution = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    start_date = models.DateField(db_index=True)
    end_date = models.DateField()
    description = models.TextField()
    certificate_url = models.ImageField(upload_to='education_images/', blank=True)

    def __str__(self):
        return self.degree

class Experience(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    start_date = models.DateField(db_index=True)
    end_date = models.DateField()
    description = models.TextField()
    certificate_url = models.ImageField(upload_to='experience_images/', blank=True)

    def __str__(self):
        return self.title
