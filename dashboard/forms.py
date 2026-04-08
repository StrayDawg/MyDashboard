from django import forms

from .models import TaskType, TaskDetail


class TaskTypeForm(forms.ModelForm):
    class Meta:
        model = TaskType
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "e.g., DataSync, Reporting, Maintenance",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-textarea",
                "rows": 4,
                "placeholder": "Brief description of this task type...",
            }),
        }


class TaskDetailForm(forms.ModelForm):
    class Meta:
        model = TaskDetail
        fields = ["task_name", "description", "task_type", "is_active"]
        widgets = {
            "task_name": forms.TextInput(attrs={
                "class": "form-input",
                "placeholder": "Task name",
            }),
            "description": forms.Textarea(attrs={
                "class": "form-textarea",
                "rows": 4,
                "placeholder": "Task description...",
            }),
            "task_type": forms.Select(attrs={
                "class": "form-select",
            }),
            "is_active": forms.CheckboxInput(attrs={
                "class": "form-checkbox",
            }),
        }
