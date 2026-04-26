from django.contrib import admin
from django.utils import timezone
from .models import Category, Weapon, Inquiry

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'updated_at')
    search_fields = ('name',)

@admin.register(Weapon)
class WeaponAdmin(admin.ModelAdmin):
    list_display = ('name', 'weapon_type', 'category', 'price', 'stock', 'manufacturer', 'caliber')
    list_filter = ('weapon_type', 'category', 'manufacturer')
    search_fields = ('name', 'manufacturer', 'caliber')
    list_editable = ('price', 'stock')

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'weapon', 'quantity', 'status', 'created_at', 'reviewed_by')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'weapon__name')
    list_editable = ('status',)
    readonly_fields = ('created_at', 'updated_at', 'reviewed_at')
    
    fieldsets = (
        ('Inquiry Details', {
            'fields': ('user', 'weapon', 'quantity', 'message')
        }),
        ('Review', {
            'fields': ('status', 'response_message', 'reviewed_by', 'reviewed_at')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if change and 'status' in form.changed_data:
            obj.reviewed_by = request.user
            obj.reviewed_at = timezone.now()
        super().save_model(request, obj, form, change)
