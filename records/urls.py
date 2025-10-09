from django.urls import path
from .views import MedicalRecordListView, MedicalRecordCreateView

app_name = 'records'

urlpatterns = [
    path('record/new/', MedicalRecordCreateView.as_view(), name='record_create'),
    path('my-records/', MedicalRecordListView.as_view(), name='my_records'),
    path('history/', MedicalRecordListView.as_view(), name='medical-records'),
]

