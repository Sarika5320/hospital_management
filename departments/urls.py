from django.urls import path
from departments.views.list import DepartmentListView
from departments.views.detail import DepartmentDetailView

app_name = "departments"

urlpatterns = [
    path('', DepartmentListView.as_view(), name='list'),
    path('<int:pk>/', DepartmentDetailView.as_view(), name='detail'),
]