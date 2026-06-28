from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu, name='menu'),
    path('profile/', views.profile, name='profile'),

    path('orders/', views.orders, name='orders'),

    path('cart/', views.cart, name='cart'),

    path('notifications/', views.notifications, name='notifications'),

    path('track-order/', views.track_order_view, name='track_order'),

    path('order-confirmed/', views.order_confirmed, name='order_confirmed'),

    path('order-details/', views.order_details, name='order_details'),

    path('staff-dashboard/', views.staff_dashboard, name='staff_dashboard'),

    path('staff-orders/', views.staff_orders, name='staff_orders'),

    path('staff-profile/', views.staff_profile, name='staff_profile'),

    path('staff-ready/', views.staff_ready, name='staff_ready'),

    path('staff-update/', views.staff_update, name='staff_update'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('admin-menu/', views.admin_menu, name='admin_menu'),

    path('admin-orders/', views.admin_orders, name='admin_orders'),

    path('admin-profile/', views.admin_profile, name='admin_profile'),

   path('admin-reports/', views.admin_reports, name='admin_reports'),

   path('admin-settings/', views.admin_settings, name='admin_settings'),

   path('admin-users/', views.admin_users, name='admin_users'),
   path('admin-users/delete/<str:username>/', views.delete_user, name='delete_user'),

]