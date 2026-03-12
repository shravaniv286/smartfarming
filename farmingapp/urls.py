from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard_view, name='dashboard'),

    path('crops/', views.crop_list, name='crop_list'),
    path('add_crop/', views.add_crop, name='add_crop'),
    path('crops/<int:id>/edit/', views.edit_crop, name='edit_crop'),
    path('crops/<int:id>/delete/', views.delete_crop, name='delete_crop'),

    path('irrigation/', views.irrigation, name='irrigation'),
    path('market/', views.market, name='market'),
    path('disease/', views.disease, name='disease'),
    path('fertilizer/', views.fertilizer, name='fertilizer'),
    path('schemes/', views.schemes, name='schemes'),
    path('pest/', views.pest, name='pest'),
    path('weather/', views.weather_view, name='weather'),

    path('profile/', views.profile, name='profile'),
]
