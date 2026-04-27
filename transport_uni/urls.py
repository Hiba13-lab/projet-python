from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from transport.views import StudentViewSet, BusViewSet, TripViewSet

router = DefaultRouter()
router.register(r'students', StudentViewSet)
router.register(r'buses', BusViewSet)
router.register(r'trips', TripViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),  
]