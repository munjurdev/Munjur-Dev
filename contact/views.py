
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .models import ContactInfo
from layouts.models import LeftSideBar

def contact(request):
    contact_info = ContactInfo.objects.first()
    leftbar = LeftSideBar.objects.first()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message was successfully submitted!')
            return redirect('contact')
        else:
            messages.error(request, 'There was an error in your form. Please correct the errors and try again.')
    else:
        form = ContactForm()
        context = {
        'contact_info': contact_info,
        'form': form,
        'leftbar': leftbar,
    }
    return render(request, 'contact.html', context )
