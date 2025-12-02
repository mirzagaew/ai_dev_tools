from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

def home(request):
    todos = Todo.objects.all()
    total = todos.count()
    completed = todos.filter(completed=True).count()
    active = total - completed
    
    context = {
        'todos': todos,
        'total': total,
        'completed': completed,
        'active': active,
    }
    return render(request, 'todos/home.html', context)

def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        if title:
            Todo.objects.create(title=title, description=description)
    return redirect('home')

def toggle_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    todo.completed = not todo.completed
    todo.save()
    return redirect('home')

def delete_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.delete()
    return redirect('home')
