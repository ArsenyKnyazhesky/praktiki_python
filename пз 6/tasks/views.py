from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Task, Category
from .forms import TaskForm, CategoryForm, RegisterForm


def home(request):
    return render(request, 'tasks/home.html')


def analysis(request):
    return render(request, 'tasks/analysis.html')


def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect('task_list')
    return render(request, 'tasks/register.html', {'form': form})


@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)
    status = request.GET.get('status')
    if status:
        tasks = tasks.filter(status=status)
    return render(request, 'tasks/task_list.html',
                  {'tasks': tasks, 'statuses': Task.STATUS, 'current': status})


@login_required
def task_create(request):
    form = TaskForm(request.POST or None, user=request.user)
    if form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Новая задача'})


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    form = TaskForm(request.POST or None, instance=task, user=request.user)
    if form.is_valid():
        form.save()
        return redirect('task_detail', pk=pk)
    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Редактирование задачи'})


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'tasks/task_detail.html', {'task': task})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_delete.html', {'task': task})


@login_required
def category_list(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        c = form.save(commit=False)
        c.user = request.user
        c.save()
        return redirect('category_list')
    cats = Category.objects.filter(user=request.user)
    return render(request, 'tasks/category_list.html', {'form': form, 'cats': cats})


@login_required
def category_delete(request, pk):
    if request.method == 'POST':
        get_object_or_404(Category, pk=pk, user=request.user).delete()
    return redirect('category_list')


@login_required
def profile(request):
    tasks = Task.objects.filter(user=request.user)
    stats = {
        'total': tasks.count(),
        'new': tasks.filter(status='new').count(),
        'work': tasks.filter(status='work').count(),
        'done': tasks.filter(status='done').count(),
    }
    return render(request, 'tasks/profile.html', {'stats': stats})