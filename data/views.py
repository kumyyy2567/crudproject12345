from django.shortcuts import render ,redirect
from decimal import Decimal
# Create your views here.
from data.models import Employee 

def list_employee(request):
    qs = Employee.objects.all()
    response = render(request, "list_employees.html",context={"data":qs})
    return response
def delete(request, empno):
    emp = Employee.objects.get(empno = empno)
    emp.delete()
    return redirect("emplist")

# def update(request,empno):
#     if request.method == "GET":
#         emp = get_object_or_404(Employee, empno=empno)
#         if request.method == "POST":
#             ename = request.POST.get("ename")
#             salary = Decimal(request.POST.get("salary"))
#             emp.ename = ename
#             emp.salary = salary
#             emp.save()
#         # return redirect("emplist")
#         return render(request,"update_employee.html", context={"emp":emp})



def add_employee(request):
    if request.method == "GET":
        return render(request, "employess.html")
    else:
        empno = int(request.POST.get("empno"))
        ename = request.POST.get("ename")
        salary = Decimal(request.POST.get("salary"))
        emp = Employee(
            empno=empno,
            ename=ename,
            salary=salary
        )
        emp.save()

        return redirect("emplist")

    


from django.shortcuts import render, redirect, get_object_or_404
from decimal import Decimal
from data.models import Employee

def update(request, empno):
    # Fetch the employee safely
    emp = get_object_or_404(Employee, empno=empno)

    if request.method == "POST":
        # Update fields from form
        emp.ename = request.POST.get("ename")
        emp.salary = Decimal(request.POST.get("salary"))
        emp.save()
        return redirect("emplist")

    # GET → show form pre-filled
    return render(request, "update_employee.html", {"emp": emp})


    