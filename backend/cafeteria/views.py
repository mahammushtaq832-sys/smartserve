from django.shortcuts import render, redirect
from django.db import transaction
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.models import User
from .models import AccessKey # Import the new model
import random
import string
from django.http import JsonResponse # For AJAX responses


def home(request):
    return render(request, 'index.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        access_key_input = request.POST.get('access_key', '').strip()

        if not email:
            return render(request, 'login.html', {'error': 'Please provide an email address.'})

        if not User.objects.filter(username=email).exists():
            return render(request, 'login.html', {'error': 'No account found with these details. Please signup to create an account.'})

        # Django کے سسٹم کے ذریعے ای میل اور پاس ورڈ کی تصدیق
        user = authenticate(request, username=email, password=password)

        # 2. اگر یوزر مل گیا ہے اور پاس ورڈ بھی درست ہے
        if user is not None and user.is_active:
            # پہلے چیک کریں کہ کیا یوزر نے کوئی Access Key فراہم کی ہے
            if access_key_input:
                # ڈیٹابیس میں اس کی (Key) کو تلاش کریں
                stored_key = AccessKey.objects.filter(key=access_key_input).first()
                
                if stored_key:
                    # اگر کی مل جائے تو چیک کریں کہ وہ اس یوزر کی ہے یا ابھی تک کسی سے لنک نہیں ہوئی
                    if stored_key.user is None or stored_key.user == user:
                        if stored_key.user is None:
                            stored_key.user = user
                            stored_key.is_used = True
                            stored_key.save()

                        login(request, user)
                        if stored_key.role == 'admin':
                            return redirect('/menu/admin-dashboard/')
                        elif stored_key.role == 'staff':
                            return redirect('/menu/staff-dashboard/')
                    else:
                        return render(request, 'login.html', {'error': 'Details do not match. No account found with this key combination. Please signup.'})
                else:
                    return render(request, 'login.html', {'error': 'Invalid Access Key. No account found. Please register.'})

            # اگر کی فراہم نہیں کی گئی، تو چیک کریں کہ کیا یہ یوزر پہلے سے ایڈمن یا اسٹاف کے طور پر لنکڈ ہے
            existing_key = AccessKey.objects.filter(user=user).first()
            if existing_key and existing_key.role in ['admin', 'staff']:
                return render(request, 'login.html', {'error': f'Access Key required for {existing_key.role.capitalize()} login.'})

            # اگر کوئی ایڈمن/اسٹاف ریکارڈ نہیں ملا، تو عام یوزر کے طور پر لاگ ان کریں
            login(request, user)
            return redirect('/menu/')

        else:
            # اگر پاس ورڈ یا ای میل غلط ہو
            return render(request, 'login.html', {'error': 'Incorrect password or details. If you haven\'t registered yet, please signup.'})

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    # Isay absolute path '/' ke saath fix kar diya hai taake 
    # ye hamesha main index (home) page par jaye.
    return redirect('/')

def generate_random_key(prefix):
    random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"{prefix}-{random_part}"

def register_view(request):
    if request.method == 'POST':
        role = request.POST.get('role', 'user').strip().lower()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        first_name = request.POST.get('firstName', '')
        last_name = request.POST.get('lastName', '')

        try:
            with transaction.atomic():
                if not email or not password:
                    return JsonResponse({'status': 'error', 'message': 'Email and password are required.'})

                # Check if user already exists
                if User.objects.filter(username=email).exists():
                    return JsonResponse({'status': 'error', 'message': 'This email is already registered.'})

                # Create the User object
                user = User.objects.create_user(
                    username=email, 
                    email=email, 
                    password=password,
                    first_name=first_name,
                    last_name=last_name
                )

                if role == 'user':
                    return JsonResponse({'status': 'success', 'message': 'User registration successful!'})

                elif role == 'staff':
                    new_key = generate_random_key('STAFF')
                    while AccessKey.objects.filter(key=new_key).exists():
                        new_key = generate_random_key('STAFF')

                    AccessKey.objects.create(user=user, key=new_key, role=role, is_used=True)
                    return JsonResponse({'status': 'success', 'key': new_key, 'role': role, 'message': 'Staff key generated successfully!'})
                
                return JsonResponse({'status': 'error', 'message': 'Registration as Admin is not allowed through this form.'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})

    return render(request, 'register.html')


def how_it_works(request):
    return render(request, 'how-it-works.html')
