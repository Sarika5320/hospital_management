from codecs import ignore_errors
from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404
from django.http import Http404
from records.models import MedicalRecord
from doctors.models import Doctor
from records.forms import MedicalRecordForm

class DoctorMedicalRecordListView(LoginRequiredMixin, ListView):
    model = MedicalRecord
    template_name = 'records/record_list.html'
    context_object_name = 'records'

    def get_queryset(self):
        user = self.request.user
        try:
            doctor = Doctor.objects.get(user=user)
            return MedicalRecord.objects.filter(doctor=doctor).select_related('patient')
        except Doctor.DoesNotExist:
            raise Http404("Doctor profile not found.")

class DoctorMedicalRecordCreateView(LoginRequiredMixin, CreateView):
    model = MedicalRecord
    form_class = MedicalRecordForm
    template_name = 'records/record_form.html'

    def form_valid(self, form):
        doctor = get_object_or_404(Doctor, user=self.request.user)
        form.instance.doctor = doctor
        messages.success(self.request, "Medical record added successfully.")
        return super().form_valid(form)

    def get_success_url(self):
        try:
            return self.object.patient.get_absolute_url() # type: ignore
        except AttributeError:
            return reverse_lazy('records:doctor-records')

class DoctorMedicalRecordUpdateView(LoginRequiredMixin, UpdateView):
    model = MedicalRecord
    form_class = MedicalRecordForm
    template_name = 'records/record_form.html'

    def get_queryset(self):
        doctor = get_object_or_404(Doctor, user=self.request.user)
        return MedicalRecord.objects.filter(doctor=doctor)

    def get_success_url(self):
        return reverse_lazy('records:doctor-records')