
from django.contrib import admin
from .models import Project, GalleryItem

class GalleryItemInline(admin.TabularInline):
    model = GalleryItem
    extra = 1

class ProjectAdmin(admin.ModelAdmin):
    inlines = [GalleryItemInline]

admin.site.register(Project, ProjectAdmin)
admin.site.register(GalleryItem)
