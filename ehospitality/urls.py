from django.contrib import admin
from django.contrib.admin import views
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from patients.views import PatientViewSet, AppointmentViewSet, BillingViewSet
from doctors.views import DoctorViewSet, PrescriptionViewSet
from admins.views import FacilityViewSet

router = DefaultRouter()
router.register('api/patients', PatientViewSet)
router.register('api/appointments', AppointmentViewSet)
router.register('api/billings', BillingViewSet)
router.register('api/doctors', DoctorViewSet)
router.register('api/prescriptions', PrescriptionViewSet)
router.register('api/facilities', FacilityViewSet)

urlpatterns = [

    path('api/admin/', admin.site.urls),


    path('', views.home, name='home'),


    path('api/patients/', include('patients.urls')),
    path('api/doctors/', include('doctors.urls')),
    path('api/appointments/', include('appointments.urls')),
    path('api/billing/', include('billing.urls')),
    path('api/facilities/', include('facilities.urls')),


    path('api/', include('api.urls')),
]
