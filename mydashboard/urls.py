from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from dashboard.views import (
    dashboard_view,
    task_type_list,
    task_type_create,
    task_type_edit,
    task_type_delete,
    task_detail_list,
    task_detail_create,
    task_detail_edit,
    task_detail_delete,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="dashboard"), name="logout"),
    path("", dashboard_view, name="dashboard"),
    path("task-types/", task_type_list, name="task_type_list"),
    path("task-types/create/", task_type_create, name="task_type_create"),
    path("task-types/<int:pk>/edit/", task_type_edit, name="task_type_edit"),
    path("task-types/<int:pk>/delete/", task_type_delete, name="task_type_delete"),
    path("task-details/", task_detail_list, name="task_detail_list"),
    path("task-details/create/", task_detail_create, name="task_detail_create"),
    path("task-details/<int:pk>/edit/", task_detail_edit, name="task_detail_edit"),
    path("task-details/<int:pk>/delete/", task_detail_delete, name="task_detail_delete"),
]
