from django.views.generic import ListView
from departments.models import Department

class DepartmentListView(ListView):
    model = Department
    template_name = "departments/department_list.html"
    context_object_name = "departments"

    def get_queryset(self):
        return Department.objects.filter(is_active=True)