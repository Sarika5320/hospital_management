from ast import List
from django.views.generic import DetailView,ListView
from doctors.models import Doctor, Department

class DepartmentDetailView(DetailView):
    model = Department
    template_name = "departments/department_detail.html"
    context_object_name = "department"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["doctors"] = Doctor.objects.filter(department=self.object, is_active=True)  # type: ignore
        return context
    
class DepartmentListView(ListView):
    model = Department
    template_name = 'doctors/department/list.html'
    context_object_name = 'departments'
    queryset = Department.objects.filter(is_active=True).order_by('name')
