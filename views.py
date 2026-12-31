from django.contrib import messages
from django.shortcuts import render, redirect


def home(request):
    return render(request, 'home/home.html')


def about(request):
    return render(request, 'home/about.html')


def skills(request):
    return render(request, 'home/skills.html')


def projects(request):
    return render(request, 'home/projects.html')


def resume(request):
    return render(request, 'home/resume.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        if name and email and message:
            # Demo form: shows a confirmation. Connect email/DB before production.
            messages.success(request, 'Thanks! Your message has been received in this demo.')
            return redirect('contact')
        messages.error(request, 'Please fill in all fields.')
    return render(request, 'home/contact.html')
