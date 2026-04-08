from django.db import migrations


def create_default_task_types(apps, schema_editor):
    """Seed default task types."""
    TaskType = apps.get_model("dashboard", "TaskType")
    defaults = [
        {"name": "DataSync", "description": "Data synchronization tasks"},
        {"name": "Reporting", "description": "Report generation and distribution"},
        {"name": "Maintenance", "description": "Database and system maintenance"},
        {"name": "ETL", "description": "Extract, Transform, Load operations"},
        {"name": "Backup", "description": "Backup operations"},
        {"name": "Log Entry", "description": "Application and system log entries"},
    ]
    for item in defaults:
        TaskType.objects.get_or_create(name=item["name"], defaults={"description": item["description"]})


def reverse_create_default_task_types(apps, schema_editor):
    """Remove seeded task types (optional)."""
    pass


class Migration(migrations.Migration):

    dependencies = [
        ("dashboard", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_default_task_types, reverse_create_default_task_types),
    ]
