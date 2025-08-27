from rest_framework import viewsets
from .models import Patient, Appointment, Billing
from .serializers import PatientSerializer, AppointmentSerializer, BillingSerializer
from django.shortcuts import render, redirect
from .forms import PatientForm
class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer

class BillingViewSet(viewsets.ModelViewSet):
    queryset = Billing.objects.all()
    serializer_class = BillingSerializer
def register_patient(request):
    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/patients/register/')  # after saving, redirect back or to success page
    else:
        form = PatientForm()
    return render(request, 'patients/register.html', {'form': form})