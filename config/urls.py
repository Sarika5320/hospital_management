from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

# Static routes (not language-prefixed)
urlpatterns = [
    path('admin/', admin.site.urls),  # Django admin panel
]

# Language-aware routes (wrapped in i18n_patterns)
urlpatterns += i18n_patterns(
    path('', include('home.urls', namespace='home')),  # Homepage and public views
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),  # Login, signup, profile
    path('patients/', include(('patients.urls', 'patients'), namespace='patients')),  # Patient dashboard and views
    path('doctors/', include(('doctors.urls', 'doctors'), namespace='doctors')),  # Doctor dashboard and views
    path('appointments/', include(('appointments.urls', 'appointments'), namespace='appointments')),  # Booking and history
    path('records/', include(('records.urls', 'records'), namespace='records')),  # Medical records and prescriptions
    path('departments/', include('departments.urls', namespace='departments')),
    path('adminpanel/', include('adminpanel.urls', namespace='adminpanel')),

)

# Serve media files during development
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)