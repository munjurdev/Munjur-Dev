
from django.urls import path
from .views import blogs, blog_details

urlpatterns = [
    path('', blogs, name='blogs'),
    path('blog_details/<int:pk>', blog_details, name='blog_details'),
]
