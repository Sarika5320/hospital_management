from django.urls import path
from adminpanel.views.dashboard import AdminDashboardView
from adminpanel.views.patients import (
    PatientListView, PatientCreateView, PatientUpdateView, PatientDeleteView
)
from adminpanel.views.doctors import (
    DoctorListView, DoctorCreateView, DoctorUpdateView, DoctorDeleteView
)

app_name = 'adminpanel'

urlpatterns = [
    # Admin dashboard
    path('', AdminDashboardView.as_view(), name='dashboard'),

    # Patient management
    path('patients/', PatientListView.as_view(), name='patient-list'),
    path('patients/create/', PatientCreateView.as_view(), name='patient-create'),
    path('patients/<int:pk>/edit/', PatientUpdateView.as_view(), name='patient-edit'),
    path('patients/<int:pk>/delete/', PatientDeleteView.as_view(), name='patient-delete'),

    # Doctor management
    path('doctors/', DoctorListView.as_view(), name='doctor-list'),
    path('doctors/create/', DoctorCreateView.as_view(), name='doctor-create'),
    path('doctors/<int:pk>/edit/', DoctorUpdateView.as_view(), name='doctor-edit'),
    path('doctors/<int:pk>/delete/', DoctorDeleteView.as_view(), name='doctor-delete'),
]