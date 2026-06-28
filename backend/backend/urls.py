from django.contrib import admin
from django.urls import path, include 
from django.shortcuts import redirect


urlpatterns = [

    path('admin/', admin.site.urls),

    path('', include('cafeteria.urls')), # Include cafeteria app urls for home, login, register, etc.


    # MENU APP URLs
    path('menu/', include('menu.urls')),
]