from django.urls import path
from .views import HomePageView, DashboardView,CarouselSlideView


app_name = 'home'

urlpatterns = [
    path('', HomePageView.as_view(), name='home'),# Single-page route
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('carousel/', CarouselSlideView.as_view(), name='carousel')  # Authenticated dashboard
]