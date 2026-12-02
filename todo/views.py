from django.http import HttpResponse
from django.shortcuts import render
from .models import Task

def home(request):
    tasks = Task.objects.filter(is_complete=False).order_by('updated_at')
    completed_tasks = Task.objects.filter(is_complete=True)

    return render(request, 'home.html', {
        'tasks': tasks,
        'completed_tasks': completed_tasks
    })


def addTask(request):
    task = request.POST['task']
    Task.objects.create(task=task)
    return HttpResponse('The form is submitted')
    return redirect('todo_home')


# Create your views here.