from django.shortcuts import render, redirect ,get_object_or_404
from .models import Student 

# Create your views here.
def create(req):
    if req.method == 'POST':
        name = req.POST.get('name')
        email = req.POST.get('email')
        contact = req.POST.get('contact')
        age = req.POST.get('age')
        course = req.POST.get('course')

        Student.objects.create(name=name, email=email, contact=contact, age=age, course=course)
        return redirect('create')
    students = Student.objects.all()
    return render(req, 'create.html', {'students':students})


def read(req):
    students = Student.objects.all()
    return render(req, 'read.html', {'stdents':students})

        
def update(req, id):
    stu = get_object_or_404(Student, id=id)

    if req.method == 'POST':
        stu.name = req.POST.get('name')
        stu.email = req.POST.get('email')
        stu.contact = req.POST.get('contact')
        stu.age = req.POST.get('age')
        stu.course = req.POST.get('course')
        stu.save()
        return redirect('create')
    
    return render(req, 'update.html', {'stu':stu})

def delete(req, id):
    stu = get_object_or_404(Student, id=id)
    stu.delete()
    return redirect('create')


 
