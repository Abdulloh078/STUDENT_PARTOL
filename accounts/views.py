"""
accounts/views.py — register, profile va profil tahrirlash

[avvalgi dars]: register, profile.
[Custom User kengaytmasi darsi - bajarildi]: profile_edit (avatar/bio yuklash).
"""
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import (
    CustomUserCreationForm,
    CustomUserUpdateForm,
    ProfileUpdateForm,
)


def register(request):
    """Ro'yxatdan o'tish."""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()                  # parol avtomatik xeshlanadi
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    """Profil — faqat login qilganlar ko'radi."""
    return render(request, 'accounts/profile.html')


@login_required
def profile_edit(request):
    """
    Profilni tahrirlash: avatar, bio, telefon va Profile maydonlari.
    Rasm yuklash uchun request.FILES SHART (shablonda esa
    enctype="multipart/form-data").
    """
    if request.method == 'POST':
        uform = CustomUserUpdateForm(
            request.POST, request.FILES, instance=request.user
        )
        pform = ProfileUpdateForm(request.POST, instance=request.user.profile)
        if uform.is_valid() and pform.is_valid():
            uform.save()
            pform.save()
            return redirect('profile')
    else:
        uform = CustomUserUpdateForm(instance=request.user)
        pform = ProfileUpdateForm(instance=request.user.profile)
    return render(request, 'accounts/profile_edit.html',
                  {'uform': uform, 'pform': pform})
