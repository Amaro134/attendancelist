from django.shortcuts import render
from cam.models import  Student

# Create your views here.
from .models import Student
from django.shortcuts import render

from .models import Student
from django.shortcuts import render

def studentPage(request):
    if request.method == "POST":
        form_data = request.POST
        new_entry = Student(
            name=form_data.get("name"),
            student_id=form_data.get("student_id"),
            presence_status=form_data.get("presence_status"),
            date=form_data.get("date")
        )
        new_entry.save()

    # Pass all students to the template
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})



def homePage(request):
    return render(request,'index.html')


def listPage(request):
    all_students = Student.objects.all()
    context = {
        "all_student_details":all_students
    }

    
    return render(request,'list.html',context)

def viewPage(request, student_id):
    selected = Student.objects.get(id=student_id)
    if request.method == "POST":
        selected.name = request.POST.get("name")
        selected.student_id = request.POST.get("student_id")
        selected.presence_status = request.POST.get("presence_status") == "True"
        selected.date = request.POST.get("date")
        selected.save()
    context = {"selected": selected}
    return render(request, "view.html", context)


from django.shortcuts import redirect, get_object_or_404
from .models import Student

def deleteStudent(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == "POST":
        student.delete()
        return redirect('list')  # Redirect to the student list page after deletion
    return render(request, 'confirm_delete.html', {'student': student})
