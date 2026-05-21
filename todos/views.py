from django.shortcuts import render , get_object_or_404 , redirect
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return render (request, 'todos/task_list.html' , {'tasks':tasks})


def task_add(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        if title:
            Task.objects.create(title=title)

    return redirect('task_list')        


def task_toggle(request , pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')



