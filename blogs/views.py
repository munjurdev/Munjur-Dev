
from django.shortcuts import render, get_object_or_404
from .models import BlogPost
from layouts.models import LeftSideBar

def blogs(request):
    blogs_data = BlogPost.objects.select_related('category', 'author').all()
    leftbar = LeftSideBar.objects.first()
    context = {
        'blogs_data': blogs_data,
        'leftbar': leftbar,
    }
    return render(request, 'blogs.html', context=context)

def blog_details(request, pk):
    post = get_object_or_404(
        BlogPost.objects.select_related('category', 'author'),
        pk=pk
    )
    blogs_data = BlogPost.objects.select_related('category', 'author').all()
    leftbar = LeftSideBar.objects.first()
    context = {
        'post': post,
        'blogs_data': blogs_data,
        'leftbar': leftbar,
    }
    return render(request, 'blog_details.html', context)