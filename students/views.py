from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_POST, require_http_methods

from .forms import LoginForm, RegistrationForm, StudentForm
from .models import Student


def register(request):
    if request.user.is_authenticated:
        return redirect('students:dashboard')

    form = RegistrationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Your account has been created.')
            return redirect('students:dashboard')
        messages.error(request, 'Please correct the errors below.')

    return render(request, 'registration/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('students:dashboard')

    form = LoginForm(request, data=request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        messages.success(request, 'You are now logged in.')
        return redirect('students:dashboard')

    return render(request, 'registration/login.html', {'form': form})


@login_required
@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('students:login')


@login_required
@require_GET
def dashboard(request):
    query = request.GET.get('q', '').strip()
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(name__icontains=query) | Q(roll_number__icontains=query)
        )

    return render(
        request,
        'students/dashboard.html',
        {
            'students': students,
            'total_students': Student.objects.count(),
            'query': query,
        },
    )


@login_required
@require_http_methods(['GET', 'POST'])
def student_create(request):
    form = StudentForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST':
        if form.is_valid():
            student = form.save()
            messages.success(request, f'{student.name} was added successfully.')
            return redirect('students:student_detail', pk=student.pk)
        messages.error(request, 'Please correct the errors below.')

    return render(request, 'students/student_form.html', {'form': form, 'page_title': 'Add student'})


@login_required
@require_GET
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


@login_required
@require_http_methods(['GET', 'POST'])
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST if request.method == 'POST' else None, instance=student)
    if request.method == 'POST':
        if form.is_valid():
            student = form.save()
            messages.success(request, f'{student.name} was updated successfully.')
            return redirect('students:student_detail', pk=student.pk)
        messages.error(request, 'Please correct the errors below.')

    return render(
        request,
        'students/student_form.html',
        {'form': form, 'student': student, 'page_title': 'Edit student'},
    )


@login_required
@require_http_methods(['GET', 'POST'])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student_name = student.name
        student.delete()
        messages.success(request, f'{student_name} was deleted successfully.')
        return redirect('students:dashboard')

    return render(request, 'students/student_confirm_delete.html', {'student': student})
