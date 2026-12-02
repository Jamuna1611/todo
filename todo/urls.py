from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='todo_home'),
    path('addTask/', views.addTask, name='addTask'),
]