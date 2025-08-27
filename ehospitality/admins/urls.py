from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_facility, name='facility-add'),
    path('list/', views.list_facilities, name='facility-list'),
]
