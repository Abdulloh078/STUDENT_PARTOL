"""
accounts/forms.py — Registration va Profil tahrirlash formalari

[QADAM 3 - avvalgi dars]: CustomUserCreationForm (register).
[Custom User kengaytmasi darsi - bajarildi]:
   + CustomUserUpdateForm (avatar, bio va boshqalarni tahrirlash)
   + ProfileUpdateForm (Profile modeli maydonlari)
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Profile


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    phone_number = forms.CharField(max_length=20, required=False)

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'first_name', 'last_name',
                  'phone_number', 'password1', 'password2']


# ---- YANGI (shu dars): profilni tahrirlash ----
class CustomUserUpdateForm(forms.ModelForm):
    """User'ning o'zidagi maydonlar (avatar, bio ham shu yerda)."""
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'phone_number', 'avatar', 'bio']


class ProfileUpdateForm(forms.ModelForm):
    """Profile modelidagi qo'shimcha maydonlar."""
    class Meta:
        model = Profile
        fields = ['birth_date', 'address', 'website']
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }
