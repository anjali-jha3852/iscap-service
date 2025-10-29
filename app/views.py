from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout

# Create your views here.
@login_required(login_url='/')
def home(request):
    return render(request, 'index.html')

@login_required(login_url='/')
def courses(request): 
    return render(request,'courses.html')

@login_required(login_url='/')
def about(request):
    return render(request,'about.html')

@login_required(login_url='/')
def certificates(request): 
    return render(request,'certificates.html')

@login_required(login_url='/')
def internship(request): 
    return render(request,'internship.html')

@login_required(login_url='/')
def resume(request): 
    return render(request,'resume.html')

@login_required(login_url='/')
def codeskill(request): 
    return render(request,'codeskill.html')

@login_required(login_url='/')
def softskill(request): 
    return render(request,'softskill.html')

# login/logout


def login(request):
    # if user is already logged in then redirect user to the home route
    if request.user.is_authenticated:
        # User is logged in
        return redirect('home')
    else:
        # User is not logged in, redirect to login
         return render(request, 'login.html' )  # 'account_login' is the default Allauth login URL name

def logout(request):
    auth_logout(request) 
    return redirect("/")

def cancelled(request):
    return redirect("/")