from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils import timezone
from .models import Weapon, Category, Inquiry
from .forms import WeaponForm, CategoryForm

def home(request):
    latest_weapons = Weapon.objects.order_by('-created_at')[:6]
    categories = Category.objects.all()
    return render(request, 'weapons/home.html', {
        'latest_weapons': latest_weapons,
        'categories': categories,
    })

def weapon_list(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    weapon_type = request.GET.get('type', '')
    
    weapons = Weapon.objects.all()
    
    if query:
        weapons = weapons.filter(
            Q(name__icontains=query) |
            Q(manufacturer__icontains=query) |
            Q(caliber__icontains=query) |
            Q(description__icontains=query)
        )
    
    if category_id:
        weapons = weapons.filter(category_id=category_id)
    
    if weapon_type:
        weapons = weapons.filter(weapon_type=weapon_type)
    
    paginator = Paginator(weapons, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    return render(request, 'weapons/weapon_list.html', {
        'page_obj': page_obj,
        'categories': categories,
        'query': query,
        'selected_category': category_id,
        'selected_type': weapon_type,
    })

def weapon_detail(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)
    return render(request, 'weapons/weapon_detail.html', {'weapon': weapon})

@login_required
@user_passes_test(lambda u: u.is_staff)
def weapon_create(request):
    if request.method == 'POST':
        form = WeaponForm(request.POST, request.FILES)
        if form.is_valid():
            weapon = form.save()
            messages.success(request, f'Weapon "{weapon.name}" created successfully!')
            return redirect('weapon_detail', pk=weapon.pk)
    else:
        form = WeaponForm()
    
    return render(request, 'weapons/weapon_form.html', {
        'form': form,
        'title': 'Add New Weapon',
        'button_text': 'Create Weapon'
    })

@login_required
@user_passes_test(lambda u: u.is_staff)
def weapon_update(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)
    
    if request.method == 'POST':
        form = WeaponForm(request.POST, request.FILES, instance=weapon)
        if form.is_valid():
            weapon = form.save()
            messages.success(request, f'Weapon "{weapon.name}" updated successfully!')
            return redirect('weapon_detail', pk=weapon.pk)
    else:
        form = WeaponForm(instance=weapon)
    
    return render(request, 'weapons/weapon_form.html', {
        'form': form,
        'weapon': weapon,
        'title': 'Update Weapon',
        'button_text': 'Update Weapon'
    })

@login_required
@user_passes_test(lambda u: u.is_staff)
def weapon_delete(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)
    
    if request.method == 'POST':
        weapon.delete()
        messages.success(request, f'Weapon "{weapon.name}" deleted successfully!')
        return redirect('weapon_list')
    
    return render(request, 'weapons/weapon_confirm_delete.html', {'weapon': weapon})

@login_required
@user_passes_test(lambda u: u.is_staff)
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'weapons/category_list.html', {'categories': categories})

@login_required
@user_passes_test(lambda u: u.is_staff)
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save()
            messages.success(request, f'Category "{category.name}" created successfully!')
            return redirect('category_list')
    else:
        form = CategoryForm()
    
    return render(request, 'weapons/category_form.html', {
        'form': form,
        'title': 'Add New Category',
        'button_text': 'Create Category'
    })

@login_required
def inquiry_list(request):
    inquiries = Inquiry.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'weapons/inquiry_list.html', {'inquiries': inquiries})

@login_required
@user_passes_test(lambda u: u.is_staff)
def admin_inquiry_list(request):
    status_filter = request.GET.get('status', '')
    inquiries = Inquiry.objects.all().order_by('-created_at')
    
    if status_filter:
        inquiries = inquiries.filter(status=status_filter)
    
    return render(request, 'weapons/admin_inquiry_list.html', {
        'inquiries': inquiries,
        'status_filter': status_filter
    })

@login_required
@user_passes_test(lambda u: u.is_staff)
def inquiry_review(request, pk):
    inquiry = get_object_or_404(Inquiry, pk=pk)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        response_message = request.POST.get('response_message', '')
        
        if action in ['approve', 'reject']:
            inquiry.status = 'approved' if action == 'approve' else 'rejected'
            inquiry.response_message = response_message
            inquiry.reviewed_by = request.user
            inquiry.reviewed_at = timezone.now()
            inquiry.save()
            
            action_text = 'approved' if action == 'approve' else 'rejected'
            messages.success(request, f'Inquiry {action_text} successfully!')
            return redirect('admin_inquiry_list')
    
    return render(request, 'weapons/inquiry_review.html', {'inquiry': inquiry})

@login_required
def inquiry_create(request, weapon_pk):
    weapon = get_object_or_404(Weapon, pk=weapon_pk)
    
    if request.method == 'POST':
        quantity = request.POST.get('quantity', 1)
        message = request.POST.get('message', '')
        
        # Check if user already has a pending inquiry for this weapon
        existing_inquiry = Inquiry.objects.filter(
            user=request.user,
            weapon=weapon,
            status='pending'
        ).first()
        
        if existing_inquiry:
            messages.warning(request, 'You already have a pending inquiry for this item.')
            return redirect('weapon_detail', pk=weapon.pk)
        
        inquiry = Inquiry.objects.create(
            user=request.user,
            weapon=weapon,
            quantity=quantity,
            message=message
        )
        
        messages.success(request, f'Inquiry submitted for "{weapon.name}". An officer will review your request.')
        return redirect('inquiry_list')
    
    return render(request, 'weapons/inquiry_form.html', {'weapon': weapon})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = UserCreationForm()
    
    return render(request, 'weapons/signup.html', {'form': form})
