from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


def auth_login(request):
    if request.user.is_authenticated:
        return redirect("index")

    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:
            login(request, user)  # type: ignore
            messages.success(request, f"Hey {username},login successful")
            return redirect("index")
        else:
            error = "Invalid username or password"

    return render(request, "accounts/login.html", {"error": error})


def register(request):
    if request.user.is_authenticated:
        return redirect("index")

    error = None

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            error = "Passwords do not match"

        elif User.objects.filter(username=username).exists():
            error = "Username already exists"
        elif User.objects.filter(email=email).exists():
            error = "Email already exists"
        else:
            user = User.objects.create_user(
                username=username, password=password, email=email
            )
            messages.success(request, f"Hey {username},your register is successful!")
            login(request, user)  # type: ignore

            return redirect("index")

    return render(request, "accounts/register.html", {"error": error})


def auth_logout(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, f"Logout successful!")
        return redirect("index")
