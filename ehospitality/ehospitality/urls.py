from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from patients.views import PatientViewSet, AppointmentViewSet, BillingViewSet
from doctors.views import DoctorViewSet, PrescriptionViewSet
from admins.views import FacilityViewSet
from django.shortcuts import render

# homepage view
def home(request):
    return render(request, 'home.html')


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
    path('', home),
    path('patients',include('patients.urls')),
]
