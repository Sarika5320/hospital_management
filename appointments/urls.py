
from django.urls import path
from .views import (
    AppointmentCreateView,
    AppointmentUpdateView,
    AppointmentDeleteView,
    AppointmentListView
)
from django.views.generic import TemplateView

app_name = 'appointments'

urlpatterns = [
    path('book/', AppointmentCreateView.as_view(), name='book'),
    path('reschedule/<int:pk>/', AppointmentUpdateView.as_view(), name='reschedule'),
    path('cancel/<int:pk>/', AppointmentDeleteView.as_view(), name='cancel'),
    path('list/', AppointmentListView.as_view(), name='list'),
    path('success/', TemplateView.as_view(template_name='appointments/success.html'), name='success'),
]