from django.shortcuts import render, redirect
from rest_framework import viewsets

from .forms import DoctorForm
from .models import Doctor, Prescription
from .serializers import DoctorSerializer, PrescriptionSerializer


def register_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('doctors/list/')
    else:
        form = DoctorForm()
    return render(request, 'doctors/register.html', {'form': form})

def list_doctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctors/list.html', {'doctors': doctors})
def register(request):
    return render(request, 'doctors/register.html')

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer

class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer