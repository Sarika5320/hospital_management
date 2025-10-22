from django.urls import path
from django.contrib.auth import views as auth_views

from accounts.views.auth import (
    CustomLoginView,
    CustomLogoutView,
    CustomPasswordResetDoneView,
    CustomPasswordResetCompleteView,
)

from accounts.views.redirects import RegisterPatientView
from accounts.views.profile import ProfileView,ProfileUpdateView

app_name = 'accounts'

urlpatterns = [

    #login, logout, register routes
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('register/', RegisterPatientView.as_view(), name='register'),

    #profile routes
    path("profile/", ProfileView.as_view(), name="profile"),
    path("profile/edit/", ProfileUpdateView.as_view(), name="profile-update"),

    #password reset routes
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='accounts/password_reset_form.html'
    ), name='password_reset'),

    path('password-reset/done/', CustomPasswordResetDoneView.as_view(), name='password_reset_done'),

    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/password_reset_confirm.html'
    ), name='password_reset_confirm'),

    path('reset/done/', CustomPasswordResetCompleteView.as_view(), name='password_reset_complete'),
]