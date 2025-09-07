from django.http import HttpResponse
from django.shortcuts import render
from employees.models import Employee

def home(request):
    #return HttpResponse("Hello, world.")
    #return HttpResponse("<h3>Hello, world.</h3>")

    employees = Employee.objects.all()
    context = {
        'employees': employees
    }
    return render(request, 'home.html', context=context)