from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

# Static routes (not language-prefixed)
urlpatterns = [
    path('admin/', admin.site.urls),  # Django admin panel
]

# Language-aware routes
urlpatterns += i18n_patterns(
    path('', include(('home.urls', 'home'), namespace='home')),  # Public homepage
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
    path('patients/', include(('patients.urls', 'patients'), namespace='patients')),
    path('doctors/', include(('doctors.urls', 'doctors'), namespace='doctors')),
    path('appointments/', include(('appointments.urls', 'appointments'), namespace='appointments')),
    path('records/', include(('records.urls', 'records'), namespace='records')),
    path('departments/', include(('departments.urls', 'departments'), namespace='departments')),
    path('adminpanel/', include(('adminpanel.urls', 'adminpanel'), namespace='adminpanel')),  # Custom admin dashboard
)

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)