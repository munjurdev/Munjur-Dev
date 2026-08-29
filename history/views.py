from django.shortcuts import render
from .models import Education, Experience
from layouts.models import LeftSideBar

def history(request):
    educations = Education.objects.all()
    experiences = Experience.objects.all()
    leftbar = LeftSideBar.objects.first()
    context = {
        'educations': educations,
        'experiences': experiences,
        'leftbar': leftbar,
    }
    return render(request, 'history.html', context=context)