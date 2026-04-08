from django.conf import settings
from django.db import models


class TaskType(models.Model):
    """Managed model: represents a category or type of task."""
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        ordering = ["name"]

    def __str__(self) -> str:
        return self.name


class TaskDetail(models.Model):
    """Managed model: detailed metadata about a task, linked to a task type."""
    task_name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    task_type = models.ForeignKey(TaskType, on_delete=models.PROTECT, related_name="task_details")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        managed = True
        ordering = ["-created_at"]
        unique_together = ("task_name", "task_type")

    def __str__(self) -> str:
        return f"{self.task_name} ({self.task_type.name})"


class TaskExecution(models.Model):
    """Managed model: task execution records with optional link to TaskDetail."""
    task_name = models.CharField(max_length=255)
    status = models.CharField(max_length=50)
    started_at = models.DateTimeField()
    finished_at = models.DateTimeField(null=True, blank=True)
    duration_seconds = models.FloatField(null=True, blank=True)
    details = models.TextField(null=True, blank=True)
    task_detail = models.ForeignKey(
        TaskDetail,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="executions"
    )
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)

    class Meta:
        managed = True
        db_table = "TaskExecution"
        ordering = ["-started_at"]


class LogEntry(models.Model):
    """Managed model: application and system log entries."""
    LEVEL_CHOICES = [
        ("DEBUG", "Debug"),
        ("INFO", "Info"),
        ("WARNING", "Warning"),
        ("ERROR", "Error"),
        ("CRITICAL", "Critical"),
    ]
    
    timestamp = models.DateTimeField()
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="INFO")
    message = models.TextField()
    source = models.CharField(max_length=255, default="System")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        ordering = ["-timestamp"]

    def __str__(self) -> str:
        return f"[{self.level}] {self.source} - {self.message[:50]}"

    def __str__(self) -> str:
        return f"{self.task_name} ({self.status})"
