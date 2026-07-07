from django.contrib import admin
from django.urls import path
from TaskApp.views import TaskDetailView, TaskListView, LoginView, RegistrationView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tasks/', TaskListView.as_view(), name='task-list'),
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegistrationView.as_view(), name='register'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
]
