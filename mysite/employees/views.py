from django.shortcuts import render
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from .models import Employee

# Create your views here.
def employee_detail(request, pk):
    # try:
    #     employee = Employee.objects.get(pk=pk)        
    # except:
    #     # Employee does not exist
    #     raise Http404

    employee = get_object_or_404(Employee, pk=pk)
    context = {
        'employee': employee
    }
    #return HttpResponse(f"{employee.first_name} {employee.last_name}")
    return render(request, 'employee_detail.html', context={'employee': employee})