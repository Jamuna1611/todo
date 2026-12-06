from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .models import Task


def home(request):
    tasks = Task.objects.filter(is_complete=False).order_by('updated_at')
    completed_tasks = Task.objects.filter(is_complete=True)

    return render(request, 'home.html', {
        'tasks': tasks,
        'completed_tasks': completed_tasks
    })


def addTask(request):
    if request.method == 'POST':
        task = request.POST.get('task')
        if task:
            Task.objects.create(task=task)

    return redirect('todo_home')


def mark_as_done(request, pk):
    task = Task.objects.get(pk=pk)
    task.is_complete = True
    task.save()

    return redirect('todo_home')

def mark_as_undone(request, pk):
    task = Task.objects.get(pk=pk)
    task.is_complete = False
    task.save()
    return redirect('todo_home')

def edit_task(request, pk):
    get_task = get_object_or_404(Task, pk=pk)

    if request.method == 'POST':
        new_task = request.POST['task']
        get_task.task = new_task
        get_task.save()
        return redirect('home')

    else:
        context = {
            'get_task': get_task,
        }
        return render(request, 'edit_task.html', context)
    
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('home')
