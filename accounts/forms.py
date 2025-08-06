from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class CustomUserRegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'phone', 'email', 'password1', 'password2']

class CustomLoginForm(AuthenticationForm):
    username = forms.EmailField(label='Email')  # Still 'username' but accepts email
