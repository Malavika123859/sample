from django.shortcuts import render,redirect,get_object_or_404
from .models import librarian,category,book
from django.contrib import messages
from student.models import booking
import datetime
from student.models import studentregistration



# Create your views here.
def home(request):
   return render(request,'common/index.html')
def adminhome(request):
    return render(request,'librarian/adminhome.html')

def login_user(request):
    if 'username' in request.session:
        return redirect('admin')
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        try:
            librarian.objects.get(username=username,password=password)
            request.session['username']=username
            return redirect('admin')
        except:
            messages.info(request,'user not found please try again')
            return redirect('login_user')
    return render(request,'common/login.html')


def logout(request):
    if 'username' in request.session:
        request.session.flush()
    return redirect('home')


# def lib(request):
#     s=librarian.objects.all()
#     return render(request,'librarian/library.html',{'data':s})


def categories(request):
   if request.method=='POST':
      categoryname=request.POST['categoryname']
      c=category.objects.create(categoryname=categoryname)
      c.save()
   return render(request,'librarian/categry.html')


def books(request):
    if request.method=='POST':
        title=request.POST['title']
        author=request.POST['author']
        if len(request.FILES)>0:
            coverphoto=request.FILES['coverphoto']
        else:
            coverphoto='no image'
        numberofcopies=request.POST['numberofcopies']
        categoryid=request.POST['categoryid']
        b=book.objects.create(title=title,author=author,coverphoto=coverphoto,numberofcopies=numberofcopies,categoryid_id=categoryid)
        b.save()
    c=category.objects.all()
    return render(request,'librarian/boks.html',{'cdata':c})

def viewcategory(request):
    c=category.objects.all()
    return render(request,'librarian/ctry.html',{'cn':c})

# 
def getbooks(request):
    a=request.GET['co']
    s=book.objects.filter(categoryid_id=a)
    return render(request,'student/viewdetails.html',{'data':s})


def viewbooks(request):
    b=book.objects.all()
    return render(request,'librarian/viewboks.html',{'book':b})


def deletebooks(request,id):
    book.objects.filter(id=id).delete()
    return redirect('viewbooks')


def editbooks(request,id):
    s=get_object_or_404(book,id=id)
    if request.method=='POST':
        title=request.POST['title']
        author=request.POST['author']
        numberofcopies=request.POST['numberofcopies']
        categoryid=request.POST['categoryid']
        s.title=title
        s.author=author
        s.numberofcopies=numberofcopies
        s.categoryid_id=categoryid
        if 'coverphoto' in request.FILES:
           s.coverphoto=request.FILES['coverphoto']
        s.save()
        return redirect('viewbooks')
    s=book.objects.filter(id=id)
    c=category.objects.all()
    return render(request,'librarian/editboks.html',{'bok':s,'c':c})


def viewreturn(request):
    r=booking.objects.filter(status='returned')
    return render(request,'librarian/returned.html',{'rt':r})
    

def accepted(request,id):
    b=get_object_or_404(booking,id=id)
    b.returndate=datetime.datetime.now()
    b.status="accepted"
    b.save()

    bk=get_object_or_404(book,id=b.bookid_id)
    copies=bk.numberofcopies
    bk.numberofcopies=copies+1
    return redirect('viewreturn')



def forgot(request):
    if request.method=='POST':
        username=request.POST['username']
        data=studentregistration.objects.filter(username=username)
        if len(data)>0:
            request.session['newid']=data[0].id
            messages.success(request,'user found')
            return redirect('reset')
        else:
            messages.info(request,'user not found')
    return render(request,'common/forgtpass.html')


def reset(request):
    if request.method=='POST':
        name=request.POST['name']
        try:
            studentregistration.objects.get(name=name)
            messages.success(request,'user found')
            return redirect('new')
        except:
            messages.info(request,'user not found please try again')
            return redirect('reset')
    return render(request,'common/resetpas.html')


def new(request):
    if request.method=='POST':
        id=request.session['newid']
        password=request.POST['password']
        confirmpassword=request.POST['confirmpassword']
        if password == confirmpassword:
            studentregistration.objects.filter(id=id).update(password=confirmpassword)
            messages.success(request,'password updated')
            return redirect('login_user') 
        else:
            messages.info(request,'password and confirmpassword does not match')
            return redirect('new')
    return render(request,'common/newpage.html')































