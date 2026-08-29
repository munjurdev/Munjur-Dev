from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100, db_index=True)
    cover_image = models.ImageField(upload_to='project_images/')
    description = models.TextField()
    live_project_url = models.URLField(blank=True, null=True)
    duration = models.CharField(max_length=100, null=True)
    status = models.CharField(max_length=50)

    class Meta:
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'

    def __str__(self):
        return self.title

class GalleryItem(models.Model):
    project = models.ForeignKey(Project, related_name='gallery_items', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='gallery_images/')
    category = models.CharField(max_length=100, db_index=True)

    class Meta:
        verbose_name = 'Gallery Item'
        verbose_name_plural = 'Gallery Items'
