from django.shortcuts import render, redirect
from rest_framework import viewsets

from .forms import FacilityForm
from .models import Facility
from .serializers import FacilitySerializer


def add_facility(request):
    if request.method == 'POST':
        form = FacilityForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/facilities/list/')
    else:
        form = FacilityForm()
    return render(request, 'facilities/add.html', {'form': form})

def list_facilities(request):
    facilities = Facility.objects.all()
    return render(request, 'facilities/list.html', {'facilities': facilities})


class FacilityViewSet(viewsets.ModelViewSet):
    queryset = Facility.objects.all()   # ✅ required
    serializer_class = FacilitySerializer