from django.shortcuts import render
from .models import LeftSideBar

def layouts(request):
    if request.method == 'GET':
        leftbar = LeftSideBar.objects.first()
        context = {
            'leftbar': leftbar,
        }
        return render(request, 'layouts.html', context)
    return render(request, 'layouts.html', context)