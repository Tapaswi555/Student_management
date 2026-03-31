from django.shortcuts import render, redirect
from .models import Student
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import StudentRecordForm

# ---------------- HOME (RESTRICTED) ----------------
@login_required(login_url='login')
def home(request):
    students = Student.objects.all()
    return render(request, 'accounts/home.html', {"students": students})

from django.contrib.auth.decorators import login_required


@login_required(login_url='login')
def student_record_form(request):

    if request.method == "POST":

        form = StudentRecordForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:

        form = StudentRecordForm()

    return render(request, 'accounts/student_record_form.html', {"form": form})


# ---------------- LOGIN ----------------
def login_view(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)

            

            return redirect('home')

        else:

            messages.error(request, "Login Failed! Invalid username or password")

    return render(request, 'accounts/login.html')


# ---------------- REGISTER ----------------
from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

def register_view(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        # Check if username already exists
        if User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists. Please choose another.")

            return redirect('register')

        # Create new user
        User.objects.create_user(username=username, password=password)

        messages.success(request, "Registration successful! Please login.")

        return redirect('login')

    return render(request, 'accounts/register.html')


# ---------------- LOGOUT ----------------
def logout_view(request):

    logout(request)

    messages.success(request, "You have been logged out")

    return redirect('login')