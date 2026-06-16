from django.shortcuts import render, redirect

# Create your views here.

from .models import Student, Group
def student_detail(request, pk):
    student = Student.objects.get(id=pk)
    return render(request, 'student_detail.html', {'student': student})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'list.html', {'students':students})


def student_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        group_id = request.POST['group']
        avatar = request.FILES.get('avatar')
        Student.objects.create(name=name, group_id=group_id, avatar=avatar)
        return redirect('student_list')
    groups = Group.objects.all()
    return render(request, 'create.html', {'groups':groups})

def student_update(request, pk):
    student = Student.objects.get(id=pk)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.group_id = request.POST['group']
        if request.FILES.get('avatar'):
            student.avatar = request.FILES['avatar']
        student.save()
        return redirect('student_list')
    groups = Group.objects.all()
    return render(request, 'update.html', {'student': student, 'groups': groups})

def student_delete(request, pk):
    student = Student.objects.get(id=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'delete.html', {'student': student})