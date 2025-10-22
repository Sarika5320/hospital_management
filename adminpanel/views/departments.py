from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from departments.models import Department
from django.urls import reverse_lazy
from django.urls import reverse
from departments.forms import DepartmentForm
from django.contrib import messages
from django.shortcuts import render

class AdminDepartmentListView(ListView):
    model = Department
    template_name = 'departments/list.html'  # ✅ moved to departments/templates/departments/list.html
    context_object_name = 'departments'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context



class AdminDepartmentDetailView(DetailView):
    model = Department
    template_name = 'departments/detail.html'
    context_object_name = 'department'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context


class AdminDepartmentCreateView(CreateView):
    model = Department
    fields = ['name', 'description']
    template_name = 'departments/form.html'  # ✅ moved to departments/templates/departments/form.html
    success_url = reverse_lazy('adminpanel:department-list')



class AdminDepartmentUpdateView(UpdateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'departments/form.html'
    context_object_name = 'department'

    def form_valid(self, form):
        self.object = form.save()
        messages.success(self.request, "Department updated successfully.")
        context = self.get_context_data(form=form)
        return render(self.request, self.template_name, context)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')
        return context




class AdminDepartmentDeleteView(DeleteView):
    model = Department
    template_name = 'departments/confirm_delete.html'  # ✅ create this template in departments/templates/departments/
    success_url = reverse_lazy('adminpanel:department-list')