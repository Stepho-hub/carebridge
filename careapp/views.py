from django.contrib.auth.models import User # important to
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib import messages
from careapp.models import *

# Create your views here.


def index(request):
    return render(request, "index.html")


def starter(request):
    return render(request, "starter-page.html")

def about(request):
    return render(request, "about.html")

def services(request):
    return render(request, "services.html")

def appoint(request):

  #  return render(request, "appointment.html") - only renders page on server/browser
    if request.method == "POST":
        myappointment = Appointment(
            name = request.POST['name'],
            email = request.POST['email'],
            phone = request.POST['phone'],
            datetime = request.POST['date'],
            department= request.POST['department'],
            doctor = request.POST['doctor'],
            message= request.POST['message'],
        )
        myappointment.save()
        messages.success(request, "Your appointment has been added successfully!")
        return redirect('/appointment')
    else:
        return render(request, 'appointment.html')


def departments(request):
    return render(request, "departments.html")

def doctors(request):
    return render(request, "doctors.html")

def contact(request):
    if request.method == "POST":
        contactus = Contact(
            name=request.POST['name'],
            email=request.POST['email'],
            subject=request.POST['subject'],
            message=request.POST['message'],
        )
        contactus.save()
        return redirect('/contact')
    else:
        return render(request, 'contact.html')


def show(request):
    all=Appointment.objects.all()
    return render(request, "show.html", {"all":all})


def delete(request, id):
    myappoint = Appointment.objects.get(id=id)
    myappoint.delete()
    messages.success(request, "Your appointment has been successfully deleted!")
    return redirect('/show')

def edit(request, id):
    editappointment = get_object_or_404(Appointment, id=id)

    if request.method == "POST":
        editappointment.name = request.POST.get('name')
        editappointment.email = request.POST.get('email')
        editappointment.phone = request.POST.get('phone')
        editappointment.datetime = request.POST.get('date')
        editappointment.department = request.POST.get('department')
        editappointment.doctor = request.POST.get('doctor')
        editappointment.message = request.POST.get('message')

        editappointment.save()
        messages.success(request, "Your appointment has been successfully updated!")
        return render(request, 'edit.html')

    #else:
        return render(request, 'edit.html')

    return render(request,'edit.html',{"editappointment":editappointment})



def register(request):
        """ Show the registration form """
        if request.method == 'POST':
            username = request.POST['username']
            password = request.POST['password']
            confirm_password = request.POST['confirm_password']

            # Check the password
            if password == confirm_password:
                try:
                    user = User.objects.create_user(username=username, password=password)
                    user.save()

                    # Display a message
                    messages.success(request, "Account created successfully")
                    return redirect('/')
                except:
                    # Display a message if the above fails
                    messages.error(request, "Username already exist")
            else:
                # Display a message saying passwords don't match
                messages.error(request, "Passwords do not match")

        return render(request, 'register.html')
