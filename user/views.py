from django.contrib import messages
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


# Create your views here.

def register_user(request):
    if request.POST:

        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration was successful")
        else:
            messages.error(request, f"Registration was failed {form.errors}")
        return redirect("/auth/register")

    form = UserCreationForm()
    return render(request,
                  "widgets/auth_forms.html",
                  context={"form": form})


def login_user(request):
    if request.POST:
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome {username}")
                return redirect("/")
            else:
                messages.error(request, f"Username or Password incorrect")
        return redirect("/auth/login")
    form = AuthenticationForm()
    return render(request,
                  "widgets/auth_forms.html",
                  context={"form": form})


def logout_user(request):
    logout(request)
    return redirect("/")
