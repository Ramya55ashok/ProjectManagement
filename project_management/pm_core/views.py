from django.shortcuts import render
from .models import Project, Task, Comment

def dashboard(request):
    projects = Project.objects.all()
    tasks = Task.objects.all()
    comments = Comment.objects.all()
    context = {'projects': projects, 'tasks': tasks, 'comments': comments}
    return render(request, 'dashboard.html', context)

def projects(request):
    projects = Project.objects.all()
    return render(request, 'pm_core/projects.html', {'projects': projects})

def tasks(request):
    tasks = Task.objects.all()
    return render(request, 'pm_core/tasks.html', {'tasks': tasks})

def comments(request):
    comments = Comment.objects.all()
    return render(request, 'pm_core/comments.html', {'comments': comments})