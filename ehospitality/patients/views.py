from rest_framework import viewsets
from .models import Patient, Appointment, Billing
from .serializers import PatientSerializer, AppointmentSerializer, BillingSerializer
from django.shortcuts import render, redirect
from .forms import PatientForm
from django.http import HttpResponse


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer


class BillingViewSet(viewsets.ModelViewSet):
    queryset = Billing.objects.all()
    serializer_class = BillingSerializer


def register(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, "patients/register.html", {"form": form})


def patient_list(request):
    from .models import Patient
    patients = Patient.objects.all()
    return render(request, "patients/list.html", {"patients": patients})