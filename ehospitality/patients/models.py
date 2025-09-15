from django.db import models


from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    email = models.EmailField(unique=True, max_length=191)
    phone = models.CharField(max_length=15, unique=True)
    address = models.CharField(max_length=200, null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    medical_history = models.TextField(null=True, blank=True)
    user_id = models.IntegerField(null=True, blank=True)






class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey('doctors.Doctor', on_delete=models.CASCADE)
    date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=[('Scheduled','Scheduled'),('Completed','Completed'),('Cancelled','Cancelled')])

class Billing(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=[('Paid','Paid'),('Pending','Pending')])
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name