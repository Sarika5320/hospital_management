from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView,
)
from doctors.models import Service,Doctor

#  List all active services
class ServiceListView(ListView):
    model = Service
    template_name = 'doctors/service/list.html'
    context_object_name = 'services'
    queryset = Service.objects.filter(is_active=True).select_related('department').order_by('name')


#  View service details
class ServiceDetailView(DetailView):
    model = Service
    template_name = "doctors/service/detail.html"
    context_object_name = "service"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        department = self.object.department # type: ignore
        context["related_doctors"] = Doctor.objects.filter(department=department)
        return context





