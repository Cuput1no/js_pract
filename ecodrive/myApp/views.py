
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate
from django.contrib.auth import login 
from .forms import *


def home_view(request):

    query = request.GET.get('q')
    selected_type = request.GET.get('type')
    
    categorized_vehicles = {}
    vehicles_queryset = Transport.objects.all()

    if request.user.is_authenticated:
        vehicles_queryset = vehicles_queryset.exclude(owner=request.user)

    if query:
        vehicles = vehicles_queryset.filter(title__icontains=query).order_by('?')
        if vehicles.exists():
            categorized_vehicles['search_results'] = vehicles

    elif selected_type:
        vehicles = vehicles_queryset.filter(vehicle_type=selected_type).order_by('?')[:6]
        if vehicles.exists():
            categorized_vehicles[selected_type] = vehicles
    else:
        categories = [choice[0] for choice in Transport.TYPE_CHOICES]
        for cat in categories:
            vehicles = vehicles_queryset.filter(vehicle_type=cat).order_by('?')[:6]
            if vehicles.exists():
                categorized_vehicles[cat] = vehicles

    return render(request, 'home.html', {'categorized_vehicles': categorized_vehicles})
    


def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegistrationForm()
    return render(request, 'auth/register.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data = request.POST)
        if form.is_valid():
            user = form.get_user()
            authenticate(request, user = user)
            login(request, user)
            return redirect('home')
        else:
            print(form.errors) 
    else:
        form = LoginForm()
    return render(request, 'auth/login.html', {'form': form})


    
def transport_view(request):
    if request.method == 'GET':
        vehicles = Transport.objects.filter(owner=request.user)

        context = {
            'vehicles': vehicles
        }

    return render(request, 'my_vehicles.html', context)



def add_vehicle_view(request):
    if request.method == 'POST':
        form = TransportForm(request.POST, request.FILES)
        if form.is_valid():
            transport = form.save(commit=False)

            transport.owner = request.user

            transport.save()
            return redirect('my_vehicles')
    else:
        form = TransportForm()

    return render(request, 'add_transport.html', {'form': form})



def edit_transport_view(request, pk):
    
    vehicle = get_object_or_404(Transport, pk=pk, owner=request.user)
    
    if request.method == 'POST':
        
        form = TransportForm(request.POST, request.FILES, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect('my_vehicles')
    else:
        form = TransportForm(instance=vehicle) # Форма відкриється вже з даними
    
    return render(request, 'add_transport.html', {'form': form, 'edit_mode': True})



def delete_transport_view(request, pk):
    vehicle = get_object_or_404(Transport, pk=pk, owner=request.user)
    if request.method == 'POST':
        vehicle.delete()
        return redirect('my_vehicles')
    return render(request, 'confirm_delete.html', {'vehicle': vehicle})



def detail_view(request, pk):
    vehicle = get_object_or_404(Transport, pk=pk)
    return render(request, 'detailes.html', {'vehicle': vehicle})



def profile_view(request):
    return render(request, 'profile.html')