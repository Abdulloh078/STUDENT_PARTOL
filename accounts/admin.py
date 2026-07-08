"""
accounts/admin.py — CustomUser va Profile admin panelda

[avvalgi dars]: CustomUserAdmin.
[Custom User kengaytmasi darsi - bajarildi]: Profile ro'yxatdan o'tkazildi.
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Profile


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['email', 'username', 'role', 'is_staff']
    list_filter = ['role', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        ("Qo'shimcha", {'fields': ('role', 'phone_number', 'avatar', 'bio')}),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'birth_date', 'address']
