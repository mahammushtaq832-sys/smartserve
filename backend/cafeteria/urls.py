from django.urls import path
from . import views

# These URLs are for the main cafeteria app and are included at the root level in backend/urls.py
urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('how-it-works/', views.how_it_works, name='how_it_works'),
]