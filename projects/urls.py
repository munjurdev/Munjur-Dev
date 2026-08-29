from django.urls import path
from . import views

urlpatterns = [
    path('', views.projects, name='projects'),
    path('project-detail/<int:project_id>', views.project_details, name='project_detail'),
]
