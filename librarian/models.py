from django.db import models

# Create your models here.

class librarian(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)


class category(models.Model):
    categoryname=models.CharField(max_length=100)
    def __str__(self):
        return self.categoryname


class book(models.Model):
    title=models.CharField(max_length=100)
    author=models.CharField(max_length=100)
    coverphoto=models.FileField(upload_to='media')
    numberofcopies=models.IntegerField()
    categoryid=models.ForeignKey(category,on_delete=models.CASCADE)
    def __str__(self):
        return self.title

    