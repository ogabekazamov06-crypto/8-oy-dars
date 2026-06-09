from django.shortcuts import render,redirect
from django.contrib.auth import  login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm,LoginForm

# Create your views here.


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Royxatdan otdingiz')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request,'user/register.html',{'form':form})

def login_view(request):
    if request.method == "POST":
        form  = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request,'Tizimga kirdingiz')
            return redirect('index')
    else:
        form = LoginForm()
    return render(request,'user/register.html',{'form':form})


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    messages.success(request,'Tizimdan chiqdingiz')
    return redirect('login')

