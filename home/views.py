from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import SignupForm,LoginForm,ContactForm
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
# Create your views here.
def index_page(request):
    form = ContactForm()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Optionally save/send email
            from django.contrib import messages
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('index_page')
    return render(request, 'index.html', {'form': form})
def login_view(request):
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {username}!")
                return redirect('index_page')
            else:
                messages.error(request, "Invalid username or password")

    return render(request, 'login.html', {'form': form})

def signup_view(request):
    form = SignupForm()
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            return redirect('login_page')
    return render(request, 'signup.html', {'form': form})
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('index_page')

def contact_view(request):
    form = ContactForm()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  # saves to database automatically
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('contact_page')
    return render(request, 'contact.html', {'form': form})
