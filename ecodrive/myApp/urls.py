from django.urls import path

from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('login/', views.login_view, name='login'),
    path('my_vehicles/', views.transport_view, name='my_vehicles'),
    path('add_transport/', views.add_vehicle_view, name='add_transport'),
    path('edit_transport/<int:pk>/', views.edit_transport_view, name='edit_transport'),
    path('delete_transport/<int:pk>/', views.delete_transport_view, name='delete_transport'),
    path('profile/', views.profile_view, name='profile'),
    path('detail_transport/<int:pk>/', views.detail_view, name='details_transport'),
]