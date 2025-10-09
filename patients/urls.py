from django.urls import path
from .views import PatientRegisterView,ProfileView,PatientDashboardView



app_name = 'patients'

urlpatterns = [
    
    
    path('dashboard/', PatientDashboardView.as_view(), name='patient-dashboard'),
    path('register/', PatientRegisterView.as_view(), name='patient-register'),
    path('profile/<int:pk>/', ProfileView.as_view(), name='profile'),

    
]