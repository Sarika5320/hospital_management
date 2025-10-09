from django.urls import path
from django.contrib.auth import views as auth_views
from .views import (
    CustomLoginView, CustomLogoutView, RegisterPatientView,
    CustomPasswordResetDoneView, CustomPasswordResetCompleteView,ProfileView


)

app_name = 'accounts'

urlpatterns = [
    

    path("profile/", ProfileView.as_view(), name="profile"),

    # Login view with role-based redirect and toast
    path('login/', CustomLoginView.as_view(), name='login'),

    # Logout view redirects to homepage
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    

    # Redirect to patient registration form
    path('register/', RegisterPatientView.as_view(), name='register'),

    # Password reset request form (enter email)
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='accounts/password_reset_form.html'
    ), name='password_reset'),

    # Toast: Email sent confirmation
    path('password-reset/done/', CustomPasswordResetDoneView.as_view(), name='password_reset_done'),

    #  Password reset link confirmation (new password form)
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/password_reset_confirm.html'
    ), name='password_reset_confirm'),

    # Toast: Password reset complete
    path('reset/done/', CustomPasswordResetCompleteView.as_view(), name='password_reset_complete'),
]