from django.shortcuts import render,redirect,get_object_or_404
from .models import studentregistration,booking 
from django.contrib import messages
from librarian.models import librarian,book
import datetime


# Create your views here.

def studhome(request):
    return render(request,'studenthome.html')


def form(request):
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        gender=request.POST['gender']
        if len(request.FILES)>0:
            profilephoto=request.FILES['profilephoto']
        else:
            profilephoto='no image'
        address=request.POST['address']
        username=request.POST['username']
        password=request.POST['password']
        s=studentregistration.objects.create(name=name,age=age,gender=gender,profilephoto=profilephoto,address=address,username=username,password=password)
        s.save()
    return render(request,'common/registerform.html')

# def login_user(request):
#     if 'username' in request.session:
#         return redirect('form')
#     if request.method=='POST':
#         username=request.POST['username']
#         password=request.POST['password']
#         try:
#             studentregistration.objects.get(username=username,password=password)
#             request.session['username']=username
#             return redirect('form')
#         except:
#             messages.info(request,'user not found please try again')
#             return redirect('login_user')
#     return render(request,'common/login.html')



def login_user(request):
    if 'id' in request.session and 'role' in request.session:
        if request.session['role']=='librarian':
            return redirect('adminhome')
        else:
            return redirect('studenthome')
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        adm=librarian.objects.filter(username=username,password=password).first()
        std=studentregistration.objects.filter(username=username,password=password).first()
        if adm:
            request.session['id']=adm.id
            request.session['role']='librarian'
            return redirect('adminhome')
        elif std:
            request.session['id']=std.id
            request.session['role']='student'
            return redirect('studenthome')
        else:
            messages.error(request,"invalid username or password please try again....")
            return redirect('login_user')
    return render(request,'common/login.html')




def logout(request):
    if 'id' in request.session and 'role' in request.session:
        request.session.flush()
    return redirect('home')



def studenthome(request):
    return render(request,'student/studenthome.html')


def viewbooks_forstudents(request):
    a=book.objects.all()
    return render(request,'student/viewdetails.html',{'data':a})

def getboks(request,id):
    bk=book.objects.get(id=id)
    studentid=request.session['id']
    bookingdate=datetime.datetime.now()
    number=bk.numberofcopies
    if number==0:
        messages.warning(request,"book not available")
        return redirect('viewbooks_forstudents')
    else:
        b=booking.objects.create(bookid_id=id,studentid_id=studentid,bookingdate=bookingdate,returndate='null')
        b.save()
        quantity=number-1
        book.objects.filter(id=id).update(numberofcopies=quantity)
    return redirect('viewbooks_forstudents')


def viewbok(request):
    std=request.session['id']
    n=booking.objects.filter(studentid_id=std)
    return render(request,'student/viewbooks.html',{'b':n})

def returnbok(request,id):
    returndate=datetime.datetime.now()
    booking.objects.filter(id=id).update(returndate=returndate,status='returned')
    return redirect('viewbok')

def viewprofile(request):
    uid=request.session['id']
    v=studentregistration.objects.filter(id=uid)
    return render(request,'student/profile.html',{'p':v})
  

def editprofile(request,id):
    p=get_object_or_404(studentregistration,id=id)
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        gender=request.POST['gender']
        address=request.POST['address']
        username=request.POST['username']
        p.name=name
        p.age=age
        p.gender=gender
        p.address=address
        p.username=username
        if 'profilephoto' in request.FILES:
            p.profilephoto=request.FILES['profilephoto']
        p.save()
        return redirect('viewprofile')
    p=studentregistration.objects.filter(id=id)
    return render(request,'student/editprofile.html',{'pr':p})