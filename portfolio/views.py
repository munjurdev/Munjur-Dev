from django.shortcuts import render, get_object_or_404
from .models import Project
from home.models import Testimonial, Counter
from layouts.models import LeftSideBar

def portfolio(request):
    projects_data = Project.objects.all()
    leftbar = LeftSideBar.objects.first()
    context = {
        'projects_data': projects_data,
        'leftbar': leftbar,
    }
    return render(request, 'portfolio.html', context=context)

def portfolio_details(request, project_id):
    project = get_object_or_404(
        Project.objects.prefetch_related('gallery_items'),
        id=project_id
    )
    testimonials = Testimonial.objects.all()
    counters = Counter.objects.all()
    leftbar = LeftSideBar.objects.first()
    context = {
        'project': project,
        'testimonials': testimonials,
        'counters': counters,
        'leftbar': leftbar,
    }
    return render(request, 'portfolio_details.html', context=context)
