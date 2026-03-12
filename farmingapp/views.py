from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Crop, Weather


def home(request):
    return render(request, 'home.html')


def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not password:
            messages.error(request, "Username and password are required.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        else:
            User.objects.create_user(username=username, email=email, password=password)
            messages.success(request, "Registration successful. Please log in.")
            return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful.")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')


@login_required
def dashboard_view(request):
    return render(request, 'dashboard.html')


@login_required
def crop_list(request):
    crops = Crop.objects.all()
    return render(request, 'crop_list.html', {'crops': crops})


@login_required
def add_crop(request):
    if request.method == "POST":
        crop_name = request.POST.get('crop_name', '').strip()
        season = request.POST.get('season', '').strip()
        soil_type = request.POST.get('soil_type', '').strip()

        if crop_name and season and soil_type:
            Crop.objects.create(crop_name=crop_name, season=season, soil_type=soil_type)
            messages.success(request, "Crop added successfully.")
            return redirect('crop_list')
        else:
            messages.error(request, "All fields are required.")

    return render(request, 'add_crop.html')


@login_required
def edit_crop(request, id):
    crop = get_object_or_404(Crop, id=id)

    if request.method == 'POST':
        crop_name = request.POST.get('crop_name', '').strip()
        season = request.POST.get('season', '').strip()
        soil_type = request.POST.get('soil_type', '').strip()

        if crop_name and season and soil_type:
            crop.crop_name = crop_name
            crop.season = season
            crop.soil_type = soil_type
            crop.save()
            messages.success(request, "Crop updated successfully.")
            return redirect('crop_list')
        else:
            messages.error(request, "All fields are required.")

    return render(request, 'edit_crop.html', {'crop': crop})


@login_required
def delete_crop(request, id):
    crop = get_object_or_404(Crop, id=id)
    if request.method == 'POST':
        crop.delete()
        messages.success(request, "Crop deleted successfully.")
        return redirect('crop_list')
    return redirect('crop_list')


@login_required
def irrigation(request):
    return render(request, 'irrigation.html')


@login_required
def market(request):
    return render(request, 'market.html')


@login_required
def disease(request):
    return render(request, 'disease.html')


@login_required
def fertilizer(request):
    return render(request, 'fertilizer.html')


@login_required
def schemes(request):
    return render(request, 'schemes.html')


@login_required
def pest(request):
    return render(request, 'pest.html')


@login_required 
def weather_view(request):
    weather = Weather.objects.all()

    return render(request, 'weather.html', {'weather': weather})

@login_required
def profile(request):
    return render(request, 'profile.html')


def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')
