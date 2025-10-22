from django.views.generic.edit import FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import redirect
from appointments.forms import ServiceBookingForm
from appointments.models import Appointment
from doctors.models import Service
from patients.models import Patient

class BookServiceView(LoginRequiredMixin, FormView):
    template_name = "services/book_service.html"
    form_class = ServiceBookingForm

    def form_valid(self, form):
        service_id = self.kwargs.get("service_id")

        # Try to fetch the service
        try:
            service = Service.objects.get(pk=service_id)
        except Service.DoesNotExist:
            messages.error(self.request, "Service not found.")
            return redirect("home:home")

        form.instance.service = service

        # Auto-fill doctor from service
        form.instance.doctor = service.doctor

        # Safely assign patient
        try:
            form.instance.patient = Patient.objects.get(user=self.request.user)
        except Patient.DoesNotExist:
            messages.error(self.request, "Only patients can book services.")
            return redirect("home:home")

        messages.success(self.request, "Your appointment has been booked successfully.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("appointments:booking-success")