from django.db import models
from librarian.models import book

# Create your models here.
class studentregistration(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    gender=models.CharField(max_length=100)
    profilephoto=models.FileField(upload_to='media')
    address=models.TextField()
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

class booking(models.Model):
    bookid=models.ForeignKey(book,on_delete=models.CASCADE)
    studentid=models.ForeignKey(studentregistration,on_delete=models.CASCADE)
    bookingdate=models.CharField(max_length=100)
    returndate=models.CharField(max_length=100)
    status=models.CharField(max_length=100,default='pending')

    
