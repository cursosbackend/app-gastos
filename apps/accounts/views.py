from django.shortcuts import render, redirect
from django.views.generic import FormView
from django.contrib.auth import login
from .forms import RegisterForm

class RegisterView(FormView):
    template_name = 'registration/register.html'
    form_class = RegisterForm

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect('dashboard:home')
