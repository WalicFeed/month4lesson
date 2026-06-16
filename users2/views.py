from django.shortcuts import redirect, render
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.views import generic
from . import forms, models

class RegisterView(generic.CreateView):
    template_name = 'users/register.html'
    model = models.CustomUser
    form_class = forms.CustomRegisterForm
    success_url = '/login/'

    def form_valid(self, form):
        return super(RegisterView, self).form_valid(form=form)

class LoginView(generic.FormView):
    template_name = 'users/login.html'
    form_class = AuthenticationForm
    success_url = '/user_list/'

    def get_form_kwargs(self):
        kwargs = super(LoginView, self).get_form_kwargs()
        kwargs['request'] = self.request
        return kwargs

    def form_valid(self, form):
        user = form.get_user()
        login(self.request, user)
        return super(LoginView, self).form_valid(form)

class LogoutView(generic.View):
    def post(self, request):
        logout(request)
        return redirect('/login/')

    def get(self, request):
        return redirect('/login/')

class UserListView(generic.ListView):
    template_name = 'users/user_list.html'
    model = models.CustomUser
    context_object_name = 'users'

    def get_queryset(self):
        return self.model.objects.all().order_by('-id')