from django.views.generic import ListView, DetailView
from doctors.models import Doctor

class DoctorListView(ListView):
    model = Doctor
    template_name = 'doctors/doctor_list.html'
    context_object_name = 'doctors'
    queryset = Doctor.objects.filter(is_active=True).select_related('department', 'user')

class DoctorDetailView(DetailView):
    model = Doctor
    template_name = 'doctors/doctor_detail.html'
    context_object_name = 'doctor'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['available_slots'] = list(self.object.get_available_slots())  # type: ignore
        return context