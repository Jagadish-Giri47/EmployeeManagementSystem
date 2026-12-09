from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno=models.IntegerField(primary_key=True)
    depname=models.CharField(max_length=20)

class Employee(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=20)
    salary=models.FloatField()
    dept=models.ForeignKey(Dept,on_delete=models.CASCADE)
    