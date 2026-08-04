from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Users


class UserRegisterForm(forms.ModelForm):
    class Meta:
        model = Users
        fields = ['first_name', 'last_name', 'username', 'password', 'email']


class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='Username', widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class': 'form-control'}))
