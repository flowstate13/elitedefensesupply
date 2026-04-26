from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('weapons/', views.weapon_list, name='weapon_list'),
    path('weapons/<int:pk>/', views.weapon_detail, name='weapon_detail'),
    path('weapons/new/', views.weapon_create, name='weapon_create'),
    path('weapons/<int:pk>/edit/', views.weapon_update, name='weapon_update'),
    path('weapons/<int:pk>/delete/', views.weapon_delete, name='weapon_delete'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/new/', views.category_create, name='category_create'),
    path('inquiries/', views.inquiry_list, name='inquiry_list'),
    path('weapons/<int:weapon_pk>/inquire/', views.inquiry_create, name='inquiry_create'),
    path('admin/inquiries/', views.admin_inquiry_list, name='admin_inquiry_list'),
    path('admin/inquiries/<int:pk>/review/', views.inquiry_review, name='inquiry_review'),
    path('signup/', views.signup, name='signup'),
]
