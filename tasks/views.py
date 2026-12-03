from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm

def task_list(request):
    tasks = Task.objects.all()

    context = {
        'tasks': tasks
    }

    return render(request, 'tasks/task_list.html', context)

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    context = {
        'task': task
    }

    return render(request, 'tasks/task_detail.html', context)

def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')   
    elif request.method == 'GET':
        form = TaskForm()
    else:
        return redirect()
    
    context = {
        'form' : form
    }

    return render(request, 'tasks/task_form.html', context)

def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')
        
    else:
        form = TaskForm(instance=task)

    context = {'form': form, 'task': task}
    return render(request, 'tasks/task_form.html', context)

def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    context = {'task': task}
    return render(request, 'tasks/task_confirm_delete.html', context)

def task_toggle(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.is_completed = not task.is_completed
        task.save()

    return redirect('task_list')