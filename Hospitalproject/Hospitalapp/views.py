from django.shortcuts import render
from .models import Departments,Doctors
from .forms import BookingForm
# Create your views here.
def base(request):
    return render(request,'base.html')

def  home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def doctors(request):
    dict_doc={
        'doctors': Doctors.objects.all()
    }
    return render(request,'Doctors.html',dict_doc)

def contact(request):
    return render(request,'contact.html')

def departments(request):
    dict_dept={
        'dep':Departments.objects.all()
    }
    return render(request,'departments.html',dict_dept)

def booking(request):

    if request.method=='POST':
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'confirmation.html ')
    form=BookingForm()
    dict_form={
        'form':form
    }
    return render(request,'booking.html',dict_form)

