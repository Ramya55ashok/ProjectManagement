from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pm_core/', include('pm_core.urls')),  # 👈 IMPORTANT
]