from django import tasks
from django.shortcuts import get_object_or_404, redirect, render

from Todoapp.models import Task


# Create your views here.
def home(request):
    tasks = Task.objects.filter(completed=False).order_by('-created_at')
    completed_tasks = Task.objects.filter(completed=True).order_by('-created_at')
    context={
        'task': tasks,
        'completed_tasks': completed_tasks,
        
    }
    return render(request, 'home.html', context)


def add_task(request):
        title = request.POST['title']
        Task.objects.create(title=title)
        return redirect('home')
    

def mark_completed(request, pk):
    task = Task.objects.get(id=pk)
    task.completed = True
    task.save()
    return redirect('home')

def mark_undone(request, pk):
    task = Task.objects.get(id=pk)
    task.completed = False
    task.save()
    return redirect('home')

def delete_task(request, pk):
    task = Task.objects.get(id=pk)
    task.delete()
    return redirect('home')

def edit_task(request, pk):
    get_task= get_object_or_404(Task, id=pk)
    if request.method == 'POST':
        new_title = request.POST['title']
        get_task.title = new_title
        get_task.save()
        return redirect('home')   
    else: 
        context = {
            'get_task': get_task
        }  
        return render(request, 'edit_task.html', context)
    
