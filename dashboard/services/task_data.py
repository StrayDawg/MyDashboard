from dataclasses import dataclass
from datetime import datetime
from typing import List

from django.conf import settings

from dashboard.models import TaskExecution


@dataclass
class TaskSummary:
    total: int
    succeeded: int
    failed: int
    running: int


def fetch_recent_task_executions(limit: int | None = None) -> List[TaskExecution]:
    fetch_limit = limit or settings.TASK_FETCH_LIMIT
    queryset = TaskExecution.objects.all().order_by("-started_at")
    return list(queryset[:fetch_limit])


def build_summary(tasks: List[TaskExecution]) -> TaskSummary:
    succeeded = sum(1 for t in tasks if (t.status or "").lower() in {"success", "succeeded", "ok"})
    failed = sum(1 for t in tasks if (t.status or "").lower() in {"failed", "error"})
    running = sum(1 for t in tasks if (t.status or "").lower() in {"running", "in_progress", "pending"})
    return TaskSummary(total=len(tasks), succeeded=succeeded, failed=failed, running=running)


def to_chart_points(tasks: List[TaskExecution]) -> list[dict]:
    points: list[dict] = []
    for task in sorted(tasks, key=lambda x: x.started_at or datetime.min):
        label = task.started_at.strftime("%Y-%m-%d %H:%M") if task.started_at else "unknown"
        points.append(
            {
                "label": label,
                "duration": float(task.duration_seconds or 0),
                "status": (task.status or "unknown").lower(),
            }
        )
    return points
