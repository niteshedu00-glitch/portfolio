from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import render, redirect

from .forms import ContactForm
from .models import Profile, Skill
from projects.models import Project
from blog.models import Post


def home(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    latest_posts = Post.objects.filter(status='published')[:3]
    context = {
        'profile': profile,
        'skills': skills,
        'featured_projects': featured_projects,
        'latest_posts': latest_posts,
    }
    return render(request, 'core/home.html', context)


def about(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    return render(request, 'core/about.html', {'profile': profile, 'skills': skills})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            try:
                send_mail(
                    subject=f"Portfolio contact: {contact_message.subject or 'New message'}",
                    message=(
                        f"From: {contact_message.name} <{contact_message.email}>\n\n"
                        f"{contact_message.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL or 'noreply@example.com',
                    recipient_list=[settings.CONTACT_EMAIL_RECIPIENT or 'you@example.com'],
                    fail_silently=True,
                )
            except Exception:
                pass

            messages.success(request, "Thanks for reaching out! I'll get back to you soon.")
            return redirect('core:contact')
    else:
        form = ContactForm()

    return render(request, 'core/contact.html', {'form': form})
