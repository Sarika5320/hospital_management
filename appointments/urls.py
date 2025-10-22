from django.urls import path
from appointments.views import (
    AppointmentCreateView,
    AppointmentUpdateView,
    AppointmentCancelView,
    AppointmentHistoryView,
)
from appointments.views.book_service import BookServiceView
from django.views.generic import TemplateView

app_name = 'appointments'

urlpatterns = [
    # Book a new appointment with a specific doctor
    path('create/<int:doctor_id>/', AppointmentCreateView.as_view(), name='book'),

    # Reschedule an existing appointment
    path('reschedule/<int:pk>/', AppointmentUpdateView.as_view(), name='reschedule'),

    # Cancel an appointment (POST only)
    path('cancel/<int:pk>/', AppointmentCancelView.as_view(), name='cancel'),

    # View patient's appointment history
    path('history/', AppointmentHistoryView.as_view(), name='appointment-history'),

    # Book a service directly
    path('book/<int:service_id>/', BookServiceView.as_view(), name='book-service'),

    # Booking success page
    path('success/', TemplateView.as_view(template_name="appointments/booking_success.html"), name='booking-success'),
]