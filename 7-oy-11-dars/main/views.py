from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Student
from .forms import CourseForm, StudentForm
from django.contrib.auth.decorators import login_required, permission_required
from django.core.paginator import Paginator



def index(request):
    courses = Course.objects.all()
    students_list = Student.objects.select_related('course').all().order_by('id')
    search_query = request.GET.get('q', '')
    if search_query:
        students_list = students_list.filter(full_name__icontains=search_query)


    paginator = Paginator(students_list, 2)
    page_number = request.GET.get('page', 1)
    page = paginator.get_page(page_number)

    context = {
        'courses': courses,
        'page': page,
        'search_query': search_query,
    }
    return render(request, 'main/index.html', context)


def course_students(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    students = course.students.all()
    context = {
        'course': course,
        'students': students,
    }
    return render(request, 'main/course_students.html', context)


def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    context = {
        'student': student,
    }
    return render(request, 'main/detail.html', context)


@login_required(login_url='index')
@permission_required('main.add_course')
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CourseForm()
    return render(request, 'main/course_form.html', {'form': form})


@login_required(login_url='home')
@permission_required('main.add_student')
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm()
    return render(request, 'main/student_form.html', {'form': form})


@login_required(login_url='home')
@permission_required('main.change_course')
def course_update(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = CourseForm(instance=course)
    return render(request, 'main/course_form.html', {'form': form})


@login_required(login_url='home')
@permission_required('main.change_student')
def student_update(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm(instance=student)
    return render(request, 'main/student_form.html', {'form': form})


@login_required(login_url='home')
@permission_required('main.delete_course')
def course_delete(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        course.delete()
        return redirect('index')
    return render(request, 'main/course_confirm_delete.html', {'course': course})


@login_required(login_url='home')
@permission_required('main.delete_student')
def student_delete(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == 'POST':
        student.delete()
        return redirect('index')
    return render(request, 'main/student_confirm_delete.html', {'student': student})