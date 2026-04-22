from django.contrib import admin
from django.urls import path 
from . import views

urlpatterns = [
  path('', views.home, name='home'),
  path('addtask/', views.add_task, name='addtask'),
  path('mark_completed/<int:pk>/', views.mark_completed, name='mark_completed'),
  path('mark_undone/<int:pk>/', views.mark_undone, name='mark_undone'),
  path('delete_task/<int:pk>/', views.delete_task, name='delete_task'),
  path('edit_task/<int:pk>/', views.edit_task, name='edit_task')
]