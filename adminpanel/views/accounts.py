from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse, reverse_lazy
from django import forms
from accounts.models import CustomUser
from accounts.forms import CustomUserForm
from django.contrib import messages
from django.shortcuts import render



# 🔹 Admin-only access mixin
class AdminOnlyMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and ( # type: ignore
            self.request.user.is_superuser or self.request.user.role == 'admin' # type: ignore
        )

# 🔹 List all users
class AdminAccountListView(AdminOnlyMixin, ListView):
    model = CustomUser
    template_name = 'accounts/list.html'
    context_object_name = 'accounts'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


# 🔹 Create a new user (admin-only)
class AdminUserCreationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class AdminAccountCreateView(AdminOnlyMixin, CreateView):
    model = CustomUser
    form_class = AdminUserCreationForm
    template_name = 'accounts/create.html'
    success_url = reverse_lazy('adminpanel:account-list')

# 🔹 Update user info
class AdminAccountUpdateView(UpdateView):
    model = CustomUser
    form_class = CustomUserForm
    template_name = 'accounts/form.html'
    context_object_name = 'customuser'

    def form_valid(self, form):
        self.object = form.save()
        messages.success(self.request, "Account updated successfully.")
        context = self.get_context_data(form=form)
        return render(self.request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


# 🔹 View user details

class AdminAccountDetailView(DetailView):
    model = CustomUser
    template_name = 'accounts/detail.html'
    context_object_name = 'account'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


# 🔹 Delete user
class AdminAccountDeleteView(AdminOnlyMixin, DeleteView):
    model = CustomUser
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('adminpanel:account-list')
    context_object_name = 'user'