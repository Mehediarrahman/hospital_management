from django.shortcuts import render,redirect,HttpResponse
from myApp.models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


@login_required
def department_page(request):
    if request.method == "POST":
        add_department = request.POST.get('add_department')
        savedata = demartmentModel(
            department = add_department,

        )
        savedata.save()
        return redirect("department")

    data = demartmentModel.objects.all()
    context={
        'add_department': data
    }

    return render(request,"department/department_page.html",context)

@login_required
def doctor_page(request):
    if request.method == "POST":
        doctor_name = request.POST.get('doctor_name')
        doctor_specialization = request.POST.get('doctor_specialization')
        doctor_phone = request.POST.get('doctor_phone')
        doctor_email = request.POST.get('doctor_email')
        doctor_department_id = request.POST.get('doctor_department')
        doctor_profile = request.FILES.get('doctor_profiles_file')
        
        department_data = demartmentModel.objects.get(id=doctor_department_id)
        specialization_data = demartmentModel.objects.get(id=doctor_specialization)

        savedata=doctorModel(
            name = doctor_name,
            specialization = specialization_data,
            phone = doctor_phone,
            email = doctor_email,
            department = department_data,
            doctor_image = doctor_profile,

        )
        savedata.save()
        return redirect("doctor")
    dept_data=demartmentModel.objects.all()
    doctor_data = doctorModel.objects.all()
    context={
        'doctor_department':dept_data,
        'doctor_data': doctor_data,
    }


    return render(request,"doctor/doctor_page.html",context)

@login_required
def patient_page(request):

    if request.method =="POST":
        patient_name = request.POST.get('patient_name')
        patient_age = request.POST.get('patient_age')
        patient_gender = request.POST.get('patient_gender')
        patient_phone = request.POST.get('patient_phone')
        patient_address = request.POST.get('patient_address')
        patient_doctor_id = request.POST.get('patient_doctor_id')
        patient_image = request.FILES.get('patient_image')


        doctor_name_for_patient=doctorModel.objects.get(id=patient_doctor_id)

        savedata=patientModel(
            name = patient_name,
            age = patient_age,
            gender = patient_gender,
            phone = patient_phone,
            address = patient_address,
            doctor = doctor_name_for_patient,
            patient_image = patient_image,
        )
        savedata.save()
        return redirect("patient")

    doctors = doctorModel.objects.all()
    patient = patientModel.objects.all()

    context ={
        'doctors':doctors,
        'add_patients': patient,
    }



    return render(request,"patient/patient_page.html", context)

@login_required
def appointment_page(request):

    if request.method == "POST":
        patient_name_id =  request.POST.get('patient_name_id')
        doctor_name_id =  request.POST.get('doctor_name_id')
        appointment_date =  request.POST.get('appointment_date')
        patient_phone =  request.POST.get('patient_phone')
        patient_status =  request.POST.get('status')

        print(patient_name_id,doctor_name_id,appointment_date,patient_phone,patient_status)

        patient_name = patientModel.objects.get(id=patient_name_id)
        doctor_name = doctorModel.objects.get(id=doctor_name_id)

        print(patient_name,doctor_name)

        savedata=appointmentModel(
            patient = patient_name,
            doctor = doctor_name,
            appointment_date = appointment_date,
            phone = patient_phone,
            status = patient_status
        )
        savedata.save()
        return redirect("appointment")

    patient_info = patientModel.objects.all()
    doctor_info = doctorModel.objects.all()
    appointments=appointmentModel.objects.all()


    context = {
        'patients':patient_info,
        'doctors' : doctor_info,
        'appointments':appointments

    }
    return render(request,"appointment/appointment_page.html",context)


def homePage(request):

    Confirmed = appointmentModel.objects.filter(status="Confirmed").count()
    Cancelled = appointmentModel.objects.filter(status="Cancelled").count()
    Pending = appointmentModel.objects.filter(status="Pending").count()

    doctor_count = doctorModel.objects.all().count()
    department_count = demartmentModel.objects.all().count()
    patient_count = patientModel.objects.all().count()
    appointment_count = appointmentModel.objects.all().count()
    context={
        'doctor_count':doctor_count,
        'department_count':department_count,
        'patient_count':patient_count,
        'appointment_count': appointment_count,
        'Confirmed': Confirmed,
        'Cancelled': Cancelled,
        'Pending': Pending,

    }
    return render(request,"home/home.html",context)

@login_required
def patientDeletePage(request,id):

    data = patientModel.objects.get(id=id).delete()

    return redirect("patient")

@login_required
def doctorDeletePage(request,id):

    data = doctorModel.objects.get(id=id).delete()

    return redirect("doctor")

@login_required
def deptDeletePage(request,id):

    data = demartmentModel.objects.get(id=id).delete()

    return redirect("department")

@login_required
def appointmentDeletepage(request,id):
        
    data = appointmentModel.objects.get(id=id).delete()

    return redirect("appointment")

@login_required
def doctorEditPage(request,id):
    getID = doctorModel.objects.get(id=id)
    if request.method == "POST":
        doctor_name = request.POST.get('doctor_name')
        doctor_specialization_id = request.POST.get('doctor_specialization_id')
        doctor_phone = request.POST.get('doctor_phone')
        doctor_email = request.POST.get('doctor_email')
        doctor_department_id = request.POST.get('doctor_department_id')
        doctor_image_new = request.FILES.get('doctor_image_new')
        doctor_image_old = request.POST.get('doctor_image_old')

        
        department_data = demartmentModel.objects.get(id=doctor_department_id)
        specialization_data = demartmentModel.objects.get(id=doctor_specialization_id)

        savedata=doctorModel(
            id=id,
            name = doctor_name,
            specialization = specialization_data.department,
            phone = doctor_phone,
            email = doctor_email,
            department = department_data,

        )
        if doctor_image_new:
            savedata.doctor_image = doctor_image_new
        elif doctor_image_old:
            savedata.doctor_image =doctor_image_old
        
        savedata.save()         
        return redirect("doctor")  
     
    dept_data=demartmentModel.objects.all()
    doctor_data = doctorModel.objects.all()
    doctor_infofor_edit = doctorModel.objects.get(id=id)
    context={
        'doctor_department':dept_data,
        'doctor_data': doctor_data,
        'doctor_edit': doctor_infofor_edit,
    }
    return render(request,"doctor/doctor_edit_page.html",context)

@login_required
def patientEditPage(request,id):

    if request.method =="POST":
        patient_name = request.POST.get('patient_name')
        patient_age = request.POST.get('patient_age')
        patient_gender = request.POST.get('patient_gender')
        patient_phone = request.POST.get('patient_phone')
        patient_address = request.POST.get('patient_address')
        patient_doctor_id = request.POST.get('patient_doctor_id')
        patient_new_image = request.FILES.get('patient_new_image')
        patient_old_image = request.POST.get('patient_old_image')


        doctor_name_for_patient=doctorModel.objects.get(id=patient_doctor_id)

        savedata=patientModel(
            id=id,
            name = patient_name,
            age = patient_age,
            gender = patient_gender,
            phone = patient_phone,
            address = patient_address,
            doctor = doctor_name_for_patient,
        )
        if patient_new_image:
            savedata.patient_image = patient_new_image
        elif patient_old_image:
            patient_old_image

        savedata.save()
        return redirect("patient")

    doctors = doctorModel.objects.all()
    patient = patientModel.objects.all()
    patient_infofor_edit = patientModel.objects.get(id=id)

    context ={
        'doctors':doctors,
        'add_patients': patient,
        'patient_edit': patient_infofor_edit,
    }

    return render(request,"patient/patient_edit_page.html",context)

@login_required
def appointmentEditPage(request,id):

    if request.method == "POST":
        patient_name_id =  request.POST.get('patient_name_id')
        doctor_name_id =  request.POST.get('doctor_name_id')
        appointment_date =  request.POST.get('appointment_date')
        patient_phone =  request.POST.get('patient_phone')
        patient_status =  request.POST.get('status')

        print(patient_name_id,doctor_name_id,appointment_date,patient_phone,patient_status)

        patient_name = patientModel.objects.get(id=patient_name_id)
        doctor_name = doctorModel.objects.get(id=doctor_name_id)

        print(patient_name,doctor_name)

        savedata=appointmentModel(
            id = id,
            patient = patient_name,
            doctor = doctor_name,
            appointment_date = appointment_date,
            phone = patient_phone,
            status = patient_status
        )
        savedata.save()
        return redirect("appointment")

    patient_info = patientModel.objects.all()
    doctor_info = doctorModel.objects.all()
    appointments=appointmentModel.objects.all()
    appintment_infofor_edit = appointmentModel.objects.get(id=id)

    context = {
        'patients':patient_info,
        'doctors' : doctor_info,
        'appointment_edit':appintment_infofor_edit,
        

    }


    return render(request, "appointment/appoinment_edit_page.html",context)

@login_required
def departmentEditPage(request,id):

    if request.method == "POST":
        add_department = request.POST.get('add_department')
        savedata = demartmentModel(
            id=id,
            department = add_department,

        )
        savedata.save()
        return redirect("department")

    data = demartmentModel.objects.all()
    deparment_infofor_edit= demartmentModel.objects.get(id=id)
    context={
        'add_department': data,
        'department_edit': deparment_infofor_edit,
    }

    return render(request,"department/department_edit_page.html",context)


def loginPage(request):   

    if request.method == "POST":
        user_select = request.POST.get('user_select')
        username = request.POST.get('username')
        password  = request.POST.get('password') 

         
        user_exist = CustomuserModel.objects.filter(username=username).exists
        if not user_exist:
            messages.error(request,"user doesn't Exist")
            
        else:
            user = authenticate(username=username,password = password, user_select = user_select)
            if user:
                login(request,user)
                return redirect("appointment")
            
        
        




    return render(request,"login.html")


def loginoutPage(request):
    logout(request)
    return redirect("login")

def signupPage(request):  
    if request.method =="POST": 
        user_select = request.POST.get('user_select')
        username = request.POST.get('username')
        first_name = request.POST.get('first_name') 
        last_name  = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password') 
        confirm_password  = request.POST.get('confirm_password') 


        if password == confirm_password :
            CustomuserModel.objects.create_user(
                user_select = user_select,
                username = username,
                first_name = first_name,
                last_name = last_name,
                email = email,
                password = password,
                
                
            )
            return redirect("login")
        

    return render(request,"signup.html")