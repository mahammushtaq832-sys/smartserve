from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from cafeteria.models import AccessKey
from django.db import transaction
import random
import string

# These views are for the 'menu' app and are accessed via the '/menu/' prefix
def menu(request):
    return render(request, 'menu.html')

def profile(request):
    return render(request, 'user-profile.html')

def orders(request):
    return render(request, 'order-history.html')

def cart(request):
    return render(request, 'cart.html')

def notifications(request):
    return render(request, 'order-ready.html')

def track_order_view(request):
    return render(request, 'track-order.html')

def order_confirmed(request):
    return render(request, 'order-confirmed.html')

def order_details(request):
    return render(request, 'order-details.html')

def staff_dashboard(request):
    return render(request, 'staff/staff-dashboard.html')

def staff_orders(request):
    return render(request, 'staff/staff-orders.html')

def staff_profile(request):
    return render(request, 'staff/staff-profile.html')

def staff_ready(request):
    return render(request, 'staff/staff-ready.html')

def staff_update(request):
    return render(request, 'staff/staff-update.html')


def admin_menu(request):
    return render(request, 'admin/admin-menu.html')

def admin_orders(request):
    return render(request, 'admin/admin-orders.html')

def admin_profile(request):
    return render(request, 'admin/admin-profile.html')

def admin_reports(request):
    return render(request, 'admin/admin-reports.html')

def admin_settings(request):
    error = None
    if request.method == 'POST':
        # Form se data lena - In names ka HTML input names se match hona lazmi hai
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '').strip()

        if not email or not password:
            error = "Email and Password are required fields."
        elif User.objects.filter(username=email).exists():
            error = "A user with this email already exists."
        else:
            try:
                with transaction.atomic():
                    # 1. Django User create karna
                    user = User.objects.create_user(
                        username=email,
                        email=email,
                        password=password,
                        first_name=first_name,
                        last_name=last_name
                    )
                    user.is_staff = True # Staff member mark karein
                    user.save()

                    # 2. Staff Role aur Key assign karna
                    random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
                    staff_key = f"STAFF-{random_part}"
                    AccessKey.objects.create(user=user, key=staff_key, role='staff', is_used=True)

                    return redirect('admin_users') # Success par Users list par le jayein
            except Exception as e:
                error = f"Something went wrong: {str(e)}"

    return render(request, 'admin/admin-settings.html', {'error': error})

def admin_users(request):
    users = User.objects.all().order_by('-date_joined')
    # Har user ke liye uski role AccessKey model se check karenge
    for user in users:
        access_key = AccessKey.objects.filter(user=user).first()
        # Agar key maujood hai to uska role, warna default 'customer'
        user.role_display = access_key.role if access_key else 'customer'
        
    return render(request, 'admin/admin-users.html', {'users': users})

def delete_user(request, username):
    if request.method == 'POST':
        user = get_object_or_404(User, username=username)
        user.delete()
    return redirect('admin_users')

def admin_dashboard(request):
    context = {
        'total_users': 0,
        'total_orders': 0,
        'total_revenue': 0,
        'satisfaction_rate': 0,
    }
    return render(request, 'admin/admin-dashboard.html', context)