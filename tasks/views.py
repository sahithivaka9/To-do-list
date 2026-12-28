from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskForm
from .models import Task


def task_list(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task added to your list.")
        return redirect("task_list")

    status = request.GET.get("status", "all")
    tasks = Task.objects.all()
    if status == "active":
        tasks = tasks.filter(completed=False)
    elif status == "completed":
        tasks = tasks.filter(completed=True)
    else:
        status = "all"

    remaining_count = Task.objects.filter(completed=False).count()
    return render(
        request,
        "tasks/task_list.html",
        {
            "form": form,
            "tasks": tasks,
            "status": status,
            "remaining_count": remaining_count,
            "total_count": Task.objects.count(),
        },
    )


@require_POST
def toggle_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("task_list")


@require_POST
def delete_task(request, pk):
    get_object_or_404(Task, pk=pk).delete()
    messages.info(request, "Task deleted.")
    return redirect("task_list")


def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Task updated.")
        return redirect("task_list")
    return render(request, "tasks/edit_task.html", {"form": form, "task": task})
