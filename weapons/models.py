from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Weapon(models.Model):
    TYPE_CHOICES = [
        ('rifle', 'Rifle'),
        ('pistol', 'Pistol'),
        ('shotgun', 'Shotgun'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=200)
    weapon_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='rifle')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='weapons')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    manufacturer = models.CharField(max_length=100)
    caliber = models.CharField(max_length=50)
    image = models.ImageField(upload_to='weapons/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.weapon_type})"

class Inquiry(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inquiries')
    weapon = models.ForeignKey(Weapon, on_delete=models.CASCADE, related_name='inquiries')
    quantity = models.IntegerField(default=1)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    response_message = models.TextField(blank=True, help_text="Officer's response to the inquiry")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_inquiries')
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.weapon.name} ({self.status})"
