from django.shortcuts import render
from app.models import Employee
from django.http import HttpResponse
# Create your views here.
def list_employee(request,empno):
    try:
        emp=Employee.objects.get(empno=empno)
        response=render(request,"emp_temp.html",context={'emp':emp})
        return response
    except:
        response=HttpResponse("<h2>Invalid empno<h2>")
        return response
    

