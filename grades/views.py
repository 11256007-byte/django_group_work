from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Course, Enrollment

def index(request):
    return render(request, 'grades/index.html')

def main(request):
    student = Student.objects.first()
    enrollments = Enrollment.objects.filter(student=student)
    avg_score = sum(e.average for e in enrollments) / len(enrollments) if enrollments else 0
    return render(request, 'grades/main.html', {'student': student, 'enrollments': enrollments, 'avg_score': avg_score})

def course_detail(request, course_id):
    course = get_object_or_404(Course, course_id=course_id)
    enrollments = Enrollment.objects.filter(course=course)
    return render(request, 'grades/course_detail.html', {'course': course, 'enrollments': enrollments})

def add_course(request):
    if request.method == 'POST':
        cid = request.POST['course_id']
        name = request.POST['name']
        teacher = request.POST['teacher']
        Course.objects.create(course_id=cid, name=name, teacher=teacher)
        return redirect('main')
    return render(request, 'grades/add_course.html')

def enroll_course(request):
    student = Student.objects.first()
    courses = Course.objects.all()
    if request.method == 'POST':
        cid = request.POST['course_id']
        course = get_object_or_404(Course, course_id=cid)
        Enrollment.objects.get_or_create(student=student, course=course)
        return redirect('main')
    return render(request, 'grades/enroll_course.html', {'courses': courses})
