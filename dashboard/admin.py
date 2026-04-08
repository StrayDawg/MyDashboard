from django.contrib import admin

from .models import TaskType, TaskDetail, TaskExecution


admin.site.site_header = "Task Dashboard Administration"
admin.site.site_title = "Task Dashboard Admin"
admin.site.index_title = "Task Management Console"


@admin.register(TaskType)
class TaskTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at", "updated_at")
    search_fields = ("name", "description")
    readonly_fields = ("created_at", "updated_at")


class TaskDetailInline(admin.TabularInline):
    model = TaskDetail
    fields = ("task_name", "description", "is_active")
    extra = 1


@admin.register(TaskDetail)
class TaskDetailAdmin(admin.ModelAdmin):
    list_display = ("task_name", "task_type", "is_active", "created_at")
    list_filter = ("task_type", "is_active", "created_at")
    search_fields = ("task_name", "description")
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Task Info", {
            "fields": ("task_name", "description", "task_type", "is_active")
        }),
        ("Metadata", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        }),
    )


@admin.register(TaskExecution)
class TaskExecutionAdmin(admin.ModelAdmin):
    list_display = ("task_name", "status", "task_detail", "started_at", "finished_at", "duration_seconds")
    list_filter = ("status", "started_at", "task_detail__task_type")
    search_fields = ("task_name", "details")
    readonly_fields = ("task_name", "status", "started_at", "finished_at", "duration_seconds", "details")

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
