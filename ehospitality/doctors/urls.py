from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_doctor, name='doctor-register'),
    path('list/', views.list_doctors, name='doctor-list'),
]
