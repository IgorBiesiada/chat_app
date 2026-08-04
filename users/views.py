from django.shortcuts import render
from .models import Users
from django.contrib.auth.views import LoginView
from .forms import UserLoginForm, UserRegisterForm
from django.urls import reverse_lazy
from django.views.generic import CreateView

# Create your views here.

class UserRegisterView(CreateView):
    model = Users
    template_name = 'register.html'
    form_class = UserRegisterForm
    success_url = reverse_lazy('home')


class UserLoginView(LoginView):
    template_name = 'login.html'
    form_class = UserLoginForm
    success_url = reverse_lazy('home')
