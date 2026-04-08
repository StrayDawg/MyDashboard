import json

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.db.utils import DatabaseError
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods

from dashboard.services.log_reader import fetch_recent_log_entries
from dashboard.services.task_data import build_summary, fetch_recent_task_executions, to_chart_points
from .models import TaskType, TaskDetail, LogEntry
from .forms import TaskTypeForm, TaskDetailForm


def _to_iso(dt):
    if not dt:
        return ""
    return dt.isoformat()


def dashboard_view(request):
    tasks = []
    db_error = ""

    try:
        tasks = fetch_recent_task_executions()
    except DatabaseError as exc:
        db_error = str(exc)

    summary = build_summary(tasks)
    chart_points = to_chart_points(tasks)
    
    # Fetch log entries from both file-based logs and database
    file_logs = fetch_recent_log_entries()
    db_logs = LogEntry.objects.all().order_by('-timestamp')[:50]
    
    task_rows = [
        {
            "id": f"task-{task.id}",
            "task_name": task.task_name,
            "status": task.status,
            "started_at": _to_iso(task.started_at),
            "finished_at": _to_iso(task.finished_at),
            "duration_seconds": float(task.duration_seconds or 0),
            "details": task.details or "No additional details available.",
            "task_detail": task.task_detail.task_name if task.task_detail else "Unlinked",
            "task_type": task.task_detail.task_type.name if task.task_detail else "Unknown",
            "source": "Database",
        }
        for task in tasks
    ]
    
    # Convert file-based logs to uniform structure
    log_rows_from_files = [
        {
            "id": f"log-file-{idx}",
            "task_name": entry.source or "System Log",
            "status": entry.level.lower(),
            "started_at": entry.timestamp,
            "finished_at": "",
            "duration_seconds": 0.0,
            "details": entry.message or "No additional details available.",
            "task_detail": "Log Entry",
            "task_type": "Log Entry",
            "source": "Log File",
        }
        for idx, entry in enumerate(file_logs, start=1)
    ]
    
    # Convert database logs to uniform structure
    log_rows_from_db = [
        {
            "id": f"log-db-{log.id}",
            "task_name": log.source or "System Log",
            "status": log.level.lower(),
            "started_at": _to_iso(log.timestamp),
            "finished_at": "",
            "duration_seconds": 0.0,
            "details": log.message or "No additional details available.",
            "task_detail": "Log Entry",
            "task_type": "Log Entry",
            "source": "Log Database",
        }
        for log in db_logs
    ]
    
    # Combine all rows
    combined_rows = task_rows + log_rows_from_files + log_rows_from_db

    context = {
        "tasks": tasks,
        "summary": summary,
        "logs": list(file_logs) + list(db_logs),
        "db_error": db_error,
        "chart_points": json.dumps(chart_points),
        "combined_rows_json": json.dumps(combined_rows),
        "syncfusion_license_key": settings.SYNCFUSION_LICENSE_KEY,
    }
    return render(request, "dashboard/index.html", context)


@login_required
def task_type_list(request):
    task_types = TaskType.objects.all()
    context = {
        "page_title": "Task Types",
        "task_types": task_types,
    }
    return render(request, "dashboard/task_type_list.html", context)


@login_required
def task_type_create(request):
    if request.method == "POST":
        form = TaskTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task_type_list")
    else:
        form = TaskTypeForm()
    context = {
        "page_title": "Create Task Type",
        "form": form,
        "is_create": True,
    }
    return render(request, "dashboard/task_type_form.html", context)


@login_required
def task_type_edit(request, pk):
    task_type = get_object_or_404(TaskType, pk=pk)
    if request.method == "POST":
        form = TaskTypeForm(request.POST, instance=task_type)
        if form.is_valid():
            form.save()
            return redirect("task_type_list")
    else:
        form = TaskTypeForm(instance=task_type)
    context = {
        "page_title": f"Edit {task_type.name}",
        "form": form,
        "is_create": False,
        "object": task_type,
    }
    return render(request, "dashboard/task_type_form.html", context)


@login_required
@require_http_methods(["POST"])
def task_type_delete(request, pk):
    task_type = get_object_or_404(TaskType, pk=pk)
    task_type.delete()
    return redirect("task_type_list")


@login_required
def task_detail_list(request):
    task_details = TaskDetail.objects.select_related("task_type").all()
    context = {
        "page_title": "Task Details",
        "task_details": task_details,
    }
    return render(request, "dashboard/task_detail_list.html", context)


@login_required
def task_detail_create(request):
    if request.method == "POST":
        form = TaskDetailForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task_detail_list")
    else:
        form = TaskDetailForm()
    context = {
        "page_title": "Create Task Detail",
        "form": form,
        "is_create": True,
    }
    return render(request, "dashboard/task_detail_form.html", context)


@login_required
def task_detail_edit(request, pk):
    task_detail = get_object_or_404(TaskDetail, pk=pk)
    if request.method == "POST":
        form = TaskDetailForm(request.POST, instance=task_detail)
        if form.is_valid():
            form.save()
            return redirect("task_detail_list")
    else:
        form = TaskDetailForm(instance=task_detail)
    context = {
        "page_title": f"Edit {task_detail.task_name}",
        "form": form,
        "is_create": False,
        "object": task_detail,
    }
    return render(request, "dashboard/task_detail_form.html", context)


@login_required
@require_http_methods(["POST"])
def task_detail_delete(request, pk):
    task_detail = get_object_or_404(TaskDetail, pk=pk)
    task_detail.delete()
    return redirect("task_detail_list")
