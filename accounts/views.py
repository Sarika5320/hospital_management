from django.contrib.auth.views import LoginView, LogoutView, PasswordResetDoneView, PasswordResetCompleteView
from django.contrib.auth import authenticate, login
from django.views.generic import FormView, RedirectView,TemplateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import LoginForm


# Custom Login View with role-based redirect and toast

class CustomLoginView(FormView):
    template_name = 'accounts/login.html'
    form_class = LoginForm

    def form_valid(self, form):
        user = authenticate(
            self.request,
            username=form.cleaned_data['username'],
            password=form.cleaned_data['password']
        )
        if user:
            login(self.request, user)
            messages.success(self.request, "Welcome back! You're now logged in.")

            # Role-based redirect
            if user.is_superuser or user.is_staff:
                return redirect('adminpanel:dashboard')  # Custom admin dashboard
            else:
                return redirect('patients:patient-dashboard')  # Patient dashboard
        else:
            messages.error(self.request, "Invalid credentials.")
            return self.form_invalid(form)


# Logout View as class-based redirect
class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('home:home')


#  Patient Registration Redirect
class RegisterPatientView(RedirectView):
    pattern_name = 'patients:patient-register'


#  Toast-enabled Password Reset Done
class CustomPasswordResetDoneView(PasswordResetDoneView):
    def get(self, request, *args, **kwargs):
        messages.success(request, "Password reset email sent successfully.")
        return redirect('accounts:login')


# Toast-enabled Password Reset Complete
class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    def get(self, request, *args, **kwargs):
        messages.success(request, "Your password has been reset. You can now log in.")
        return redirect('accounts:login')
    

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "accounts/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user

        context.update({
            "user": user,
            # Add more context if needed, like user.profile or user.groups
        })

        return context

