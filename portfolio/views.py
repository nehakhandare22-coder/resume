from django.shortcuts import render
from django.shortcuts import render
from .models import About, Contact, Skill, Resume

def home(request):
    about = About.objects.first()
    contacts = Contact.objects.all()
    skills = Skill.objects.all()
    resume = Resume.objects.first()
    return render(request, 'home.html', {
        'about': about,
        'contacts': contacts,
        'skills': skills,
        'resume': resume
    })
def about(request):
    data=About.objects.all()
    return render(request,'about.html',{'image':data})
def contact(request):
    data=Contact.objects.all()
    return render(request,'contact.html',{'contacts':data})
def skills(request):
    data=Skill.objects.all()
    return render(request,'skills.html',{'skills':data})
def back(request):
    return render(request,'home.html')
def resume(request):
    data=Resume.objects.all()
    return render(request,'resume.html',{'resumes':data})