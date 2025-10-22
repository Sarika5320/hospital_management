from django.urls import path
from records.views.doctor_views import (
    DoctorMedicalRecordListView,
    DoctorMedicalRecordCreateView
)
from records.views.patient_views import PatientMedicalRecordListView

app_name = 'records'

urlpatterns = [
    # Doctor routes
    path('doctor/records/', DoctorMedicalRecordListView.as_view(), name='doctor-records'),
    path('doctor/records/new/', DoctorMedicalRecordCreateView.as_view(), name='record-create'),

    # Patient routes
    path('patient/records/', PatientMedicalRecordListView.as_view(), name='patient-records'),
]