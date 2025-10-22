from django.views.generic import TemplateView
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from departments.models import Department
from accounts.models import CustomUser
from datetime import date
from django.urls import reverse

class AdminDashboardView(TemplateView):
    template_name = 'adminpanel/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Core dashboard links
        context['dashboard_url'] = reverse('adminpanel:admin-dashboard')

        # Counts
        context['doctor_count'] = Doctor.objects.count()
        context['patient_count'] = Patient.objects.count()
        context['appointment_count'] = Appointment.objects.count()
        context['today_appointments'] = Appointment.objects.filter(date=date.today()).count()

        # Recent activity
        context['recent_patients'] = Patient.objects.order_by('-created_at')[:5]
        context['active_doctors'] = Doctor.objects.filter(is_active=True)[:5]
        context['today_appointments_list'] = Appointment.objects.filter(date=date.today())
        context['recent_users'] = CustomUser.objects.order_by('-date_joined')[:5]

        # Department overview
        context['departments'] = Department.objects.all()

        # Role breakdown
        context['admin_count'] = CustomUser.objects.filter(role='admin').count()
        context['doctor_user_count'] = CustomUser.objects.filter(role='doctor').count()
        context['patient_user_count'] = CustomUser.objects.filter(role='patient').count()

        return context