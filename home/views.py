from django.views.generic import TemplateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.http import HttpRequest, HttpResponse
from typing import Any
from doctors.models import Doctor, Department, Service
from home.models import CarouselSlide

class HomePageView(TemplateView):
    template_name = "index.html"

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        user = request.user
        if user.is_authenticated:
            if user.is_superuser:
                return redirect('/admin/')  #Redirect superusers to Django admin
            elif hasattr(user, 'role'):
                match user.role:  # type: ignore
                    case 'admin':
                        return redirect('adminpanel:admin-dashboard')
                    case 'doctor':
                        return redirect('doctors:doctor-dashboard')
                    case 'patient':
                        return redirect('patients:patient-dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context.update({
            "departments": Department.objects.filter(is_active=True),
            "carousel_images": CarouselSlide.objects.filter(is_active=True).order_by('order'),
            "services": Service.objects.filter(is_active=True).select_related('department'),
            "team": Doctor.objects.filter(is_active=True).select_related('department'),
        })
        return context


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "home/dashboard.html"

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        if request.user.is_staff or request.user.is_superuser:
            return redirect('/admin/')  # Redirect staff/admin to Django admin
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        # Add any dashboard-specific context here
        return context


class CarouselSlideView(ListView):
    model = CarouselSlide
    template_name = "_carousel.html"
    context_object_name = "carousel_images"

    def get_queryset(self):
        return CarouselSlide.objects.filter(is_active=True).order_by('order')