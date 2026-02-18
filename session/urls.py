from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path("login/", views.student_login, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("logout/", views.logout, name="logout")   
]