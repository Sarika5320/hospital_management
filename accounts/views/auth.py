from django.contrib.auth.views import PasswordResetDoneView, PasswordResetCompleteView
from django.contrib.auth import authenticate, login, logout
from django.views.generic import FormView, View
from django.contrib import messages
from django.shortcuts import redirect
from django.http import HttpRequest, HttpResponse
from accounts.forms import LoginForm

class CustomLoginView(FormView):
    template_name = 'accounts/login.html'
    form_class = LoginForm

    def form_valid(self, form) -> HttpResponse:
        request: HttpRequest = self.request
        user = authenticate(
            request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password']
        )
        if user:
            login(request, user)
            messages.success(request, "Welcome back! You're now logged in.")
            if user.is_superuser or user.is_staff:
                return redirect('/admin/')
            match getattr(user, 'role', None):
                case 'admin':
                    return redirect('adminpanel:admin-dashboard')
                case 'doctor':
                    return redirect('doctors:doctor-dashboard')
                case 'patient':
                    return redirect('patients:patient-dashboard')
            messages.warning(request, "Your role is not recognized.")
            return redirect('home:homepage')
        else:
            messages.error(request, "Invalid credentials.")
            return self.form_invalid(form)

class CustomLogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('home:home')

    def post(self, request):
        logout(request)
        return redirect('home:home')


class CustomPasswordResetDoneView(PasswordResetDoneView):
    def get(self, request, *args, **kwargs):
        messages.success(request, "Password reset email sent successfully.")
        return redirect('accounts:login')

class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    def get(self, request, *args, **kwargs):
        messages.success(request, "Your password has been reset. You can now log in.")
        return redirect('accounts:login')