from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),

    path('starter/', views.starter, name="starter"),

    path('about/', views.about, name="about"),

    path('services/', views.services, name="services"),

    path('appointment/', views.appoint, name="appointment"),

    path('departments/', views.departments, name="departments"),

    path('doctors/', views.doctors, name="doctors"),

    path('contact/', views.contact, name="contact")
]
