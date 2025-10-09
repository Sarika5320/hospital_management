from django.views.generic import TemplateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from doctors.models import Doctor, Department, Service
from .models import CarouselSlide
from django.shortcuts import redirect


class HomePageView(TemplateView):
    template_name = "home/home.html"

    def get_context_data(self, **kwargs):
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

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_staff or request.user.is_superuser:
            return redirect('/admin/')  # Redirect staff/admin to admin portal
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add any dashboard-specific context here
        return context



class CarouselSlideView(ListView):
    model = CarouselSlide
    template_name = "_carousel.html"
    context_object_name = "carousel_images"

    def get_queryset(self):
        return CarouselSlide.objects.filter(is_active=True).order_by('order')
    


