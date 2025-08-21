from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
from .views import CalendarView
from .views import TaskListView

urlpatterns = [
    path('', views.home, name='home'),
    path('task/create', views.create_task, name='task-create'),
    path('task/detailed/<int:id>/', views.detailed_task, name='task-detailed'),
    path('task/edit/<int:id>/', views.edit_task, name='task-edit'),
    path('task/delete/<int:id>/', views.delete_task, name='task-delete'),
    path('task/complete/<int:id>/', views.complete_task, name='task-complete'),
    path('task/completed/', views.completed_tasks, name='task-completed'),
    path('task/calendar', CalendarView.as_view(), name = 'calendar'),
    path('search_tasks/', views.search_tasks, name='search_tasks'),
    path('search_tasks/task/detailed/<int:id>/', views.detailed_task, name='task-detailed-search'),
    path('about/', views.about, name='about'),
    path('api/tasks/', TaskListView.as_view(), name='task-list'),
]
