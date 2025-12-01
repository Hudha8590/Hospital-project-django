from django.urls import path
from . import views

urlpatterns=[
    path('base/',views.base,),
    path('',views.home,name='home'),
    path('about/',views.about,name='about'),
    path('Doctors/',views.doctors,name='doctors'),
    path('contact/',views.contact,name='contact'),
    path('departments/',views.departments,name='departments'),
    path('booking/',views.booking,name='booking'),       
]
