from django.shortcuts import render, redirect
from .models import Task


def home(request):

    tasks = Task.objects.filter(is_completed=False)

    completed_tasks = Task.objects.filter(is_completed=True)

    return render(request, 'home.html', {
        'tasks': tasks,
        'completed_tasks': completed_tasks
    })


def add(request):

    if request.method == "POST":

        task = request.POST['task']

        Task.objects.create(task=task)

    return redirect('/')


def complete(request, id):

    task = Task.objects.get(id=id)

    task.is_completed = True

    task.save()

    return redirect('/')


def undo(request, id):

    task = Task.objects.get(id=id)

    task.is_completed = False

    task.save()

    return redirect('/')


def delete(request, id):

    task = Task.objects.get(id=id)

    task.delete()

    return redirect('/')


def edit(request, id):

    task = Task.objects.get(id=id)

    if request.method == "POST":

        new_task = request.POST['task']

        task.task = new_task

        task.save()

        return redirect('/')

    return render(request, 'edit.html', {
        'task': task
    })