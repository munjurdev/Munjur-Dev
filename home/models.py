
from django.db import models

class Banner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    background_image = models.ImageField(upload_to='banner_images/')
    button_text = models.CharField(max_length=50)

    def __str__(self):
        return self.title

class Counter(models.Model):
    title = models.CharField(max_length=100)
    count = models.IntegerField()
    plus_sign = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.title
    
class Feature(models.Model):
    name = models.CharField(max_length=100)
    is_empty = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Pricing(models.Model):
    title = models.CharField(max_length=100)
    price = models.CharField(max_length=20)
    note = models.CharField(max_length=100, blank=True, null=True)
    features = models.ManyToManyField(Feature)
    order_link = models.URLField()

    def __str__(self):
        return self.title
    
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='testimonials/')
    content = models.TextField()
    rating = models.IntegerField(default=5)  # Assuming a 5-star rating system

    def __str__(self):
        return self.name
