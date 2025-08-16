from django.shortcuts import render, redirect
from .forms import UserRegisterForm


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserRegisterForm()
    return render(request, "accounts/register.html", {"form": form})
def logout_view(request):
    logout_view(request)
    return redirect("login")

def login_view(request):
    login_view(request)
    return redirect("login")