from django.shortcuts import render, redirect

from .forms import EmployeeForm

from .models import Employee


# Upload Employee
def upload_employee(request):

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect('employee_list')

    else:

        form = EmployeeForm()

    return render(request, 'upload.html', {
        'form': form
    })


# Employee List
def employee_list(request):

    employees = Employee.objects.all()

    return render(request, 'employee_list.html', {
        'employees': employees
    })