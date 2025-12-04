from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.utils.safestring import mark_safe
from .models import CustomUser
import re

class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label="Пароль",
        strip=False,
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password', 'class': 'form-control'}),
        help_text=mark_safe(
            "Ваш пароль должен содержать как минимум 8 символов.<br>"
            "Ваш пароль не должен состоять только из цифр."
        ),
    )
    
    
    password2 = forms.CharField(
        label="Повторите пароль",
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password', 'class': 'form-control'}),
        strip=False,
        help_text="Введите тот же пароль, что и выше, для проверки.",
    )
    
    class Meta:
        model = CustomUser
        fields = ('username', 'password1', 'password2', 'first_name', 
                 'last_name', 'email', 'phone')
        labels = {
            'username': 'Логин',
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'email': 'Email',
            'phone': 'Телефон',
        }
        help_texts = {
            'username': 'Только латинские буквы и цифры, не менее 6 символов',
            'first_name': 'Только кириллические буквы',
            'last_name': 'Только кириллические буквы',
            'phone': 'Формат: 8(999)123-45-67',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Добавляем классы для стилей
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
    
    def clean_username(self):
        username = self.cleaned_data['username']
        if not re.match(r'^[a-zA-Z0-9]{6,}$', username):
            raise forms.ValidationError('Только латинские буквы и цифры, от 6 символов')
        return username
    
    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if not re.match(r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$', phone):
            raise forms.ValidationError('Формат: 8(XXX)XXX-XX-XX')
        return phone
    
    def clean_first_name(self):
        first_name = self.cleaned_data['first_name']
        if not re.match(r'^[а-яА-ЯёЁ\s]+$', first_name):
            raise forms.ValidationError('Только кириллические буквы и пробелы')
        return first_name
    
    def clean_last_name(self):
        last_name = self.cleaned_data['last_name']
        if not re.match(r'^[а-яА-ЯёЁ\s]+$', last_name):
            raise forms.ValidationError('Только кириллические буквы и пробелы')
        return last_name

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Логин'
        self.fields['password'].label = 'Пароль'
        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['password'].widget.attrs['class'] = 'form-control'