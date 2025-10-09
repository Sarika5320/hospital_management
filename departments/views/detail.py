from django.views.generic import DetailView
from departments.models import Department
from doctors.models import Doctor, Service

class DepartmentDetailView(DetailView):
    model = Department
    template_name = "departments/department_detail.html"
    context_object_name = "department"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["doctors"] = Doctor.objects.filter(department=self.object, is_active=True)#type: ignore
        context["services"] = Service.objects.filter(department=self.object, is_active=True)#type: ignore
        return context
    

