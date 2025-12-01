from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('index/', views.index, name="index"),

    path('starter/', views.starter, name="starter"),

    path('about/', views.about, name="about"),

    path('services/', views.services, name="services"),

    path('appointment/', views.appoint, name="appointment"),

    path('departments/', views.departments, name="departments"),

    path('doctors/', views.doctors, name="doctors"),

    path('contact/', views.contact, name="contact"),

    path('show/', views.show, name="show"), #url for functions without id

    path('delete/<int:id>', views.delete), # url for function with id  ---> go to show.html


    path('edit/<int:id>', views.edit),

    path('', views.register, name="register")
]
