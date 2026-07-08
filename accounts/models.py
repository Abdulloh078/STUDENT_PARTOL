"""
accounts/models.py — Custom User Model

[QADAM 1 - avvalgi dars]: CustomUser (AbstractUser, email login, role, phone).
[Custom User kengaytmasi darsi - bajarildi]:
   + avatar (ImageField) va bio (TextField) qo'shildi
   + Profile modeli (OneToOne) qo'shildi
   + signal orqali Profile avtomatik yaratiladi
"""
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models
from django.db.models.signals import post_save   # signal uchun
from django.dispatch import receiver             # signal uchun


class CustomUserManager(BaseUserManager):
    """Email asosida user va superuser yaratadi."""

    def create_user(self, email, username, password=None, **extra_fields):
        if not email:
            raise ValueError("Email majburiy.")
        email = self.normalize_email(email)
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)      # parol XESHLANADI
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')
        return self.create_user(email, username, password, **extra_fields)


class CustomUser(AbstractUser):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('teacher', 'Teacher'),
        ('admin', 'Admin'),
    ]

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='student')
    phone_number = models.CharField(max_length=20, blank=True)

    # ---- YANGI (shu dars) ----
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)  # rasm
    bio = models.TextField(blank=True)                                       # men haqimda

    USERNAME_FIELD = 'email'          # login EMAIL orqali
    REQUIRED_FIELDS = ['username']

    objects = CustomUserManager()

    def __str__(self):
        return f"{self.email} ({self.role})"


class Profile(models.Model):
    """
    CustomUser'ga OneToOne (bir-birga-bir) bog'langan qo'shimcha ma'lumotlar.
    Har bir foydalanuvchining aynan bitta profili bo'ladi.
    """
    user = models.OneToOneField(
        CustomUser, on_delete=models.CASCADE, related_name='profile'
    )
    birth_date = models.DateField(null=True, blank=True)   # tug'ilgan sana
    address = models.CharField(max_length=255, blank=True) # manzil
    website = models.URLField(blank=True)                  # shaxsiy sayt

    def __str__(self):
        return f"{self.user.email} profili"


# ===== SIGNAL: yangi user yaratilganda Profile'ni avtomatik yaratamiz =====
@receiver(post_save, sender=CustomUser)
def create_or_save_profile(sender, instance, created, **kwargs):
    if created:
        # yangi user -> yangi profil
        Profile.objects.create(user=instance)
    else:
        # mavjud user saqlanganda profilini ham saqlaymiz (agar bor bo'lsa)
        if hasattr(instance, 'profile'):
            instance.profile.save()
