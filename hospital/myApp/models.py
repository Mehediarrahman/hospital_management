from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomuserModel(AbstractUser):
    USER_name = [
        ("Doctor","Doctor"),
        ("Paitent","Paitent"),
    ]

    user_select = models.CharField(choices=USER_name,null=True)



class demartmentModel(models.Model):
    department = models.CharField(max_length=150, null=True)
        
    def __str__(self):
        return self.department
class doctorModel(models.Model):
    name = models.CharField(max_length=150, null=True)
    specialization = models.CharField(max_length=150, null=True)
    phone = models.CharField(max_length=150, null=True)
    email = models.EmailField(max_length=150, null=True)
    department = models.ForeignKey(demartmentModel, on_delete=models.CASCADE, max_length=150, null=True, related_name="department_name")
    doctor_image = models.ImageField(upload_to="Media/Doctor_profiles", null=True)
    def __str__(self):
        return self.name
class patientModel(models.Model):
    GENDER=[
      ('Male','Male'),
      ('Female','Female'),
      ('Other','Other'),
    ]

    name = models.CharField(max_length=150, null=True)
    age = models.IntegerField(null=True)
    gender = models.CharField(choices=GENDER,max_length=50, null=True)
    phone = models.CharField(max_length=50, null=True)
    address = models.TextField(max_length=200,null=True)
    doctor = models.ForeignKey(doctorModel, on_delete=models.CASCADE)
    patient_image = models.ImageField(upload_to="Media/patient_image", max_length=None, null=True)

    def __str__(self):
        return self.name

class appointmentModel(models.Model):
    STATUS=[
        ("Confirmed","Confirmed"),
        ("Cancelled","Cancelled"),
        ("Pending","Pending"),

        
        ]


    patient=models.ForeignKey(patientModel,on_delete=models.CASCADE)
    doctor=models.ForeignKey(doctorModel,on_delete=models.CASCADE)
    appointment_date=models.DateField(auto_now_add=True)
    phone=models.CharField(max_length=50, null=True)
    status=models.CharField(choices=STATUS,max_length=50,null=True)
# Create your models here.

    def __str__(self):
        return self.patient.name