from django.urls import path
from .views import blogs, blog_details

urlpatterns = [
    path('', blogs, name='blogs'),
    path('blog-detail/<int:pk>', blog_details, name='blog_detail'),
]
