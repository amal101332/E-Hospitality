from django.contrib import admin
from django.contrib.admin import views
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from patients.views import PatientViewSet, AppointmentViewSet, BillingViewSet
from doctors.views import DoctorViewSet, PrescriptionViewSet
from admins.views import FacilityViewSet

router = DefaultRouter()
router.register('patients', PatientViewSet)
router.register('appointments', AppointmentViewSet)
router.register('billings', BillingViewSet)
router.register('doctors', DoctorViewSet)
router.register('prescriptions', PrescriptionViewSet)
router.register('facilities', FacilityViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('', views.home, name='home'),
    path('patients/', include('patients.urls')),
    path('doctors/', include('doctors.urls')),
    path('facilities/', include('admins.urls')),

]
