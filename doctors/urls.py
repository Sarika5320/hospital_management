from django.urls import path
from doctors.views.profile import DoctorProfileView
from doctors.views.dashboard import DoctorDashboardView
from doctors.views.public import DoctorListView, DoctorDetailView
from doctors.views.department import  DepartmentDetailView,DepartmentListView
from doctors.views.service import ServiceListView, ServiceDetailView
    
app_name = 'doctors'

urlpatterns = [
    # Public doctor views
    path('', DoctorListView.as_view(), name='doctor-list'),
    path('<int:pk>/', DoctorDetailView.as_view(), name='doctor-detail'),

    # Doctor dashboard and profile
    path('profile/', DoctorProfileView.as_view(), name='doctor-profile'),
    path('dashboard/', DoctorDashboardView.as_view(), name='doctor-dashboard'),

    # Department views
    path('departments/', DepartmentListView.as_view(), name='department-list'),
    path('department/<int:pk>/', DepartmentDetailView.as_view(), name='department-detail'),

    # Service views
    path('services/', ServiceListView.as_view(), name='service-list'),
    path('services/<int:pk>/', ServiceDetailView.as_view(), name='service-detail'),

]