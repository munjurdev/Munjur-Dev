from django.shortcuts import render
from .models import Service, Testimonial, Counter, Banner
from .models import Pricing
from layouts.models import LeftSideBar

def home(request):
    banner = Banner.objects.first()
    service_data = Service.objects.all()
    pricing_list = Pricing.objects.prefetch_related('features').all()
    testimonials = Testimonial.objects.all()
    counters = Counter.objects.all()
    leftbar = LeftSideBar.objects.first()
    context = {
        'banner': banner,
        'service_data': service_data,
        'pricing_list': pricing_list,
        'testimonials': testimonials,
        'counters': counters,
        'leftbar': leftbar,
    }
    return render(request, 'home.html', context=context)
