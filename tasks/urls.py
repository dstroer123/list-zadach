from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/<int:pk>/complete/', views.task_complete, name='task_complete'),
    path('tasks/completed/', views.completed_tasks, name='completed_tasks'),
    path('tasks/pending/', views.pending_tasks, name='pending_tasks'),
    path('tasks/search/', views.task_search, name='task_search'),
]

urlpatterns += [
    re_path(r'^tasks/(?P<pk>\d+)/$', views.task_detail, name='task_detail'),
    re_path(r'^tasks/create/$', views.task_create, name='task_create'),
    re_path(r'^tasks/(?P<pk>\d+)/edit/$', views.task_edit, name='task_edit'),
    re_path(r'^tasks/(?P<pk>\d+)/delete/$', views.task_delete, name='task_delete'),
]