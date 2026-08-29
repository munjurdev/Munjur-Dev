from django.db import models

class ContactInfo(models.Model):
    linkedin = models.URLField(max_length=200)
    github = models.URLField(max_length=200)
    facebook = models.URLField(max_length=200)
    web = models.URLField(max_length=200, null=True)
    twitter = models.URLField(max_length=200, null=True)
    instagram = models.URLField(max_length=200, null=True)
    email = models.EmailField()
    office_phone = models.CharField(max_length=15)
    personal_phone = models.CharField(max_length=15)

    def __str__(self):
        return "Contact Information"

class GetInTouch(models.Model):
    name = models.CharField(max_length=50, blank=False)
    email = models.EmailField()
    message = models.TextField(max_length=700, blank=False)
    
    def __str__(self):
        return self.name
