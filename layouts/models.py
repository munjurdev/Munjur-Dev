from django.db import models

class LeftSideBar(models.Model):
    team_image = models.ImageField(upload_to='team_images/')
    team_name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    technology = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    cv = models.FileField(upload_to='Cv/', null=True)
    copy_write = models.CharField(max_length=100)
    developer = models.CharField(max_length=50)

    def __str__(self):
        return self.team_name