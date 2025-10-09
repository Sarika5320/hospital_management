from django.urls import path
from doctors.views.profile import DoctorProfileView
from doctors.views.dashboard import DoctorDashboardView
from doctors.views.public import DoctorListView, DoctorDetailView
from doctors.views.department import DepartmentDetailView

app_name = 'doctors'

urlpatterns = [
    # Public views
    path('', DoctorListView.as_view(), name='doctor-list'),
    path('<int:pk>/', DoctorDetailView.as_view(), name='doctor-detail'),

    # Doctor views
    path('profile/', DoctorProfileView.as_view(), name='doctor-profile'),
    path('dashboard/', DoctorDashboardView.as_view(), name='doctor-dashboard'),

    # Department view
    path('department/<int:pk>/', DepartmentDetailView.as_view(), name='department-detail'),
]