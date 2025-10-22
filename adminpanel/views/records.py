from django.views.generic import ListView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from records.models import MedicalRecord
from records.forms import MedicalRecordForm

class AdminMedicalRecordListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = MedicalRecord
    template_name = 'records/record_list.html'
    context_object_name = 'records'

    def test_func(self):
        return self.request.user.is_superuser or self.request.user.role == 'admin' # type: ignore

class AdminMedicalRecordUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = MedicalRecord
    form_class = MedicalRecordForm
    template_name = 'records/record_form.html'
    success_url = reverse_lazy('records:admin-records')

    def test_func(self):
        return self.request.user.is_superuser or self.request.user.role == 'admin' # type: ignore

class AdminMedicalRecordDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = MedicalRecord
    template_name = 'records/record_confirm_delete.html'
    success_url = reverse_lazy('records:admin-records')

    def test_func(self):
        return self.request.user.is_superuser or self.request.user.role == 'admin' # type: ignore