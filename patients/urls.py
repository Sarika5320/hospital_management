from django.urls import path
from .views import (
    PatientRegisterView,
    PatientDashboardView,
)

app_name = 'patients'

urlpatterns = [
    path('dashboard/', PatientDashboardView.as_view(), name='patient-dashboard'),
    path('register/', PatientRegisterView.as_view(), name='patient-register'),

]