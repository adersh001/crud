from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

def home(request):
    students = Student.objects.all()
    return render(request, "home.html", {"students": students})

def add_student(request):
    form = StudentForm(request.POST, request.FILES)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = StudentForm()
    return render(request, "add.html", {"form": form})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST, request.FILES, instance=student)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("home")
    return render(request, "update.html", {"form": form, "student": student})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        return redirect("home")
    return render(request, "delete.html", {"student": student})
