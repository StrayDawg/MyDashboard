from django.db import migrations
from django.utils import timezone
from datetime import timedelta


def seed_log_entries(apps, schema_editor):
    """Seed sample log entries."""
    LogEntry = apps.get_model("dashboard", "LogEntry")
    now = timezone.now()
    
    sample_logs = [
        {
            "timestamp": now - timedelta(minutes=45),
            "level": "INFO",
            "message": "DataSync task started: Syncing user data from primary to replica database.",
            "source": "TaskScheduler",
        },
        {
            "timestamp": now - timedelta(minutes=40),
            "level": "INFO",
            "message": "10,500 records synchronized successfully.",
            "source": "DataSync",
        },
        {
            "timestamp": now - timedelta(minutes=30),
            "level": "ERROR",
            "message": "Connection timeout while syncing customer records. Retrying in 30 seconds.",
            "source": "DataSync",
        },
        {
            "timestamp": now - timedelta(minutes=25),
            "level": "WARNING",
            "message": "High memory usage detected: 85% of allocated memory in use.",
            "source": "SystemMonitor",
        },
        {
            "timestamp": now - timedelta(minutes=15),
            "level": "INFO",
            "message": "Reporting job scheduled: Daily sales report generation queued.",
            "source": "ReportingEngine",
        },
        {
            "timestamp": now - timedelta(minutes=5),
            "level": "INFO",
            "message": "Maintenance window completed: Database indexes rebuilt successfully.",
            "source": "DatabaseMaintenance",
        },
    ]
    
    for log_data in sample_logs:
        LogEntry.objects.create(**log_data)


def reverse_seed_log_entries(apps, schema_editor):
    """Remove seeded log entries (optional)."""
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("dashboard", "0007_logentry"),
    ]

    operations = [
        migrations.RunPython(seed_log_entries, reverse_seed_log_entries),
    ]
