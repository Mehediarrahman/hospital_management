
from django.contrib import admin
from django.urls import path
from hospital.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', homePage, name="home"),
    path('login/', loginPage, name="login"),
    path('logout/', loginoutPage, name="logout"),
    path('signup/', signupPage, name="signup"),
    path('appointment/', appointment_page, name="appointment"),
    path('department/', department_page, name="department"),
    path('doctor/', doctor_page, name="doctor"),
    path('patient/', patient_page, name="patient"),
    path('patientdelete/<int:id>',patientDeletePage,name="patientDelete"),
    path('doctordelete/<int:id>',doctorDeletePage,name="doctorDelete"),
    path('deptdelete/<int:id>',deptDeletePage,name="deptDelete"),
    path('appointmentdelete/<int:id>',appointmentDeletepage,name="appoinmentDelete"),
    path('doctoredit/<int:id>',doctorEditPage,name="doctoredit"),
    path('patientedit/<int:id>',patientEditPage,name="patientEdit"),
    path('appointmentedit/<int:id>',appointmentEditPage,name="appointmentEdit"),
    path('departmentedit/<int:id>',departmentEditPage, name="departmentEdit"),

    
    
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
