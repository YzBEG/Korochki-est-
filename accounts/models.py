from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    phone = models.CharField(
        max_length=20,
        verbose_name='Телефон',
        help_text='Формат: 8(XXX)XXX-XX-XX'
    )
    address = models.CharField(max_length=255, blank=True, verbose_name='Адрес')
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'