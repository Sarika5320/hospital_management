from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse
from appointments.models import Appointment
from appointments.forms import AppointmentForm
from django.utils.timezone import now
from django.contrib import messages
from django.shortcuts import render

class AdminAppointmentListView(ListView):
    model = Appointment
    template_name = 'adminpanel/appointments/list.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.GET.get('status')
        doctor_id = self.request.GET.get('doctor')
        if status:
            qs = qs.filter(status=status)
        if doctor_id:
            qs = qs.filter(doctor_id=doctor_id)
        return qs.order_by('-date', '-time')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


class AdminAppointmentDetailView(DetailView):
    model = Appointment
    template_name = 'adminpanel/appointments/detail.html'
    context_object_name = 'appointment'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


class AdminAppointmentCreateView(CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'adminpanel/appointments/form.html'

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        form.instance.updated_by = self.request.user
        messages.success(self.request, "Appointment created successfully.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('adminpanel:appointment-detail', kwargs={'pk': self.object.pk}) # type: ignore

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


class AdminAppointmentUpdateView(UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'adminpanel/appointments/form.html'
    context_object_name = 'appointment'

    def form_valid(self, form):
        self.object = form.save()
        messages.success(self.request, "Appointment updated successfully.")
        context = self.get_context_data(form=form)
        return render(self.request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context



class AdminAppointmentDeleteView(DeleteView):
    model = Appointment
    template_name = 'appointments/confirm_delete.html'
    context_object_name = 'appointment'
    success_url = reverse_lazy('adminpanel:appointment-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context
