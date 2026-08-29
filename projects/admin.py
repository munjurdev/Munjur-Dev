from django.contrib import admin
from .models import Project, GalleryItem


class GalleryItemInline(admin.TabularInline):
    model = GalleryItem
    extra = 1
    verbose_name = 'Gallery Image'
    verbose_name_plural = 'Gallery Images'


class ProjectAdmin(admin.ModelAdmin):
    inlines = [GalleryItemInline]
    list_display = ('title', 'category', 'status')
    list_filter = ('category', 'status')
    search_fields = ('title', 'description')
    ordering = ('title',)


admin.site.register(Project, ProjectAdmin)
admin.site.register(GalleryItem)
