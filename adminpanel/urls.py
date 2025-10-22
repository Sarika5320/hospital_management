from django.urls import path
from adminpanel.views.dashboard import AdminDashboardView

from adminpanel.views.patients import (
    AdminPatientListView, AdminPatientDetailView,
    AdminPatientCreateView, AdminPatientUpdateView,AdminPatientDeleteView
)

from adminpanel.views.doctors import (
    AdminDoctorListView, AdminDoctorDetailView,
    AdminDoctorCreateView, AdminDoctorUpdateView,AdminDoctorDeleteView
)

from adminpanel.views.appointments import (
    AdminAppointmentListView, AdminAppointmentDetailView,
    AdminAppointmentCreateView, AdminAppointmentUpdateView,AdminAppointmentDeleteView
)

from adminpanel.views.departments import (
    AdminDepartmentListView, AdminDepartmentDetailView,
    AdminDepartmentCreateView, AdminDepartmentUpdateView,AdminDepartmentDeleteView,
)

from adminpanel.views.accounts import (
    AdminAccountListView, AdminAccountUpdateView,AdminAccountDetailView,AdminAccountDeleteView,AdminAccountCreateView
)
from adminpanel.views.records import (
  AdminMedicalRecordDeleteView, AdminMedicalRecordListView, AdminMedicalRecordUpdateView
)

app_name = 'adminpanel'

urlpatterns = [
    # Dashboard
    path('', AdminDashboardView.as_view(), name='admin-dashboard'),

    # Patients
    path('patients/', AdminPatientListView.as_view(), name='patient-list'),
    path('patients/create/', AdminPatientCreateView.as_view(), name='patient-add'),
    path('patients/<int:pk>/', AdminPatientDetailView.as_view(), name='patient-detail'),
    path('patients/<int:pk>/edit/', AdminPatientUpdateView.as_view(), name='patient-edit'),
    path('patients/<int:pk>/delete/', AdminPatientDeleteView.as_view(), name='patient-delete'),

    # Doctors
    #path('dashboard/', AdminDashboardView.as_view(), name='dashboard'),
    path('doctors/', AdminDoctorListView.as_view(), name='doctor-list'),
    path('doctors/create/', AdminDoctorCreateView.as_view(), name='doctor-add'),
    path('doctors/<int:pk>/', AdminDoctorDetailView.as_view(), name='doctor-detail'),
    path('doctors/<int:pk>/edit/', AdminDoctorUpdateView.as_view(), name='doctor-edit'),
    path('doctors/<int:pk>/delete/', AdminDoctorDeleteView.as_view(), name='doctor-delete'),

    
    # Appointments
    path('appointments/', AdminAppointmentListView.as_view(), name='appointment-list'),
    path('appointments/create/', AdminAppointmentCreateView.as_view(), name='appointment-add'),
    path('appointments/<int:pk>/', AdminAppointmentDetailView.as_view(), name='appointment-detail'),
    path('appointments/<int:pk>/edit/', AdminAppointmentUpdateView.as_view(), name='appointment-edit'),
    path('appointments/<int:pk>/delete/', AdminAppointmentDeleteView.as_view(), name='appointment-delete'),


    # Departments
    path('departments/', AdminDepartmentListView.as_view(), name='department-list'),
    path('departments/create/', AdminDepartmentCreateView.as_view(), name='department-add'),
    path('departments/<int:pk>/', AdminDepartmentDetailView.as_view(), name='department-detail'),
    path('departments/<int:pk>/edit/', AdminDepartmentUpdateView.as_view(), name='department-edit'),
    path('departments/<int:pk>/delete/', AdminDepartmentDeleteView.as_view(), name='department-delete'),

    # Accounts
    path('accounts/', AdminAccountListView.as_view(), name='account-list'),
    path('accounts/create/', AdminAccountCreateView.as_view(), name='account-create'),
    path('accounts/<int:pk>/edit/', AdminAccountUpdateView.as_view(), name='account-edit'),
    path('accounts/<int:pk>/view/', AdminAccountDetailView.as_view(), name='account-view'),
    path('accounts/<int:pk>/delete/', AdminAccountDeleteView.as_view(), name='account-delete'),
    path('accounts/<int:pk>/', AdminAccountDetailView.as_view(), name='account-detail'),



    path('records/', AdminMedicalRecordListView.as_view(), name='record-list'),
    path('records/<int:pk>/edit/', AdminMedicalRecordUpdateView.as_view(), name='record-update'),
    path('records/<int:pk>/delete/', AdminMedicalRecordDeleteView.as_view(), name='record-delete'),
]