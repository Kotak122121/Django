from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Employee
from .forms import EmployeeForm

def staff_list(request):
    employees = Employee.objects.all()
    return render(request, 'staff/staff_list.html', {'employees': employees})

def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = EmployeeForm()
    
    return render(request, 'staff/add_employee.html', {'form': form})

def edit_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('staff_list')
    else:
        form = EmployeeForm(instance=employee)
    
    return render(request, 'staff/edit_employee.html', {'form': form, 'employee': employee})

def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('staff_list')
    return render(request, 'staff/delete_employee.html', {'employee': employee})