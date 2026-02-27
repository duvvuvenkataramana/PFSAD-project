from django.shortcuts import render, redirect, get_object_or_404
from .models import Scholarship, Application
from .forms import StudentSignupForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.utils import timezone


# ------------------------------
# Home Page + Search
# ------------------------------
def scholarship_list(request):
    query = request.GET.get('q')

    # Only active scholarships
    scholarships = Scholarship.objects.filter(
        deadline__gte=timezone.now().date()
    )

    if query:
        scholarships = scholarships.filter(title__icontains=query)

    # Get applied scholarship IDs for logged-in user
    applied_scholarships = []
    if request.user.is_authenticated:
        applied_scholarships = Application.objects.filter(
            student=request.user
        ).values_list('scholarship_id', flat=True)

    return render(request, 'scholarships/list.html', {
        'scholarships': scholarships,
        'applied_scholarships': applied_scholarships
    })


# ------------------------------
# Apply for Scholarship
# ------------------------------
@login_required
def apply_scholarship(request, pk):
    scholarship = get_object_or_404(Scholarship, pk=pk)

    # Prevent duplicate application
    application, created = Application.objects.get_or_create(
        student=request.user,
        scholarship=scholarship
    )

    return redirect('scholarship_list')


# ------------------------------
# My Applications
# ------------------------------
@login_required
def my_applications(request):
    status_filter = request.GET.get('status')

    applications = Application.objects.filter(student=request.user)

    if status_filter:
        applications = applications.filter(status=status_filter)

    return render(request, 'scholarships/my_applications.html', {
        'applications': applications
    })


# ------------------------------
# Dashboard
# ------------------------------
@login_required
def dashboard(request):

    total_scholarships = Scholarship.objects.filter(
        deadline__gte=timezone.now().date()
    ).count()

    my_applications_count = Application.objects.filter(
        student=request.user
    ).count()

    approved = Application.objects.filter(
        student=request.user,
        status='Approved'
    ).count()

    context = {
        'total_scholarships': total_scholarships,
        'my_applications': my_applications_count,
        'approved': approved
    }

    return render(request, 'scholarships/dashboard.html', context)


# ------------------------------
# Signup
# ------------------------------
def signup(request):
    if request.method == 'POST':
        form = StudentSignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = StudentSignupForm()

    return render(request, 'scholarships/signup.html', {
        'form': form
    })
def scholarship_list(request):
    query = request.GET.get('q')

    scholarships = Scholarship.objects.filter(
        deadline__gte=timezone.now().date()
    )

    if query:
        scholarships = scholarships.filter(title__icontains=query)

    # ✅ Get applied scholarships for logged-in user
    applied_scholarships = []

    if request.user.is_authenticated:
        applied_scholarships = Application.objects.filter(
            student=request.user
        ).values_list('scholarship_id', flat=True)

    return render(request, 'scholarships/list.html', {
        'scholarships': scholarships,
        'applied_scholarships': applied_scholarships
    })
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from .models import Scholarship, Application


@login_required
def apply_scholarship(request, pk):
    scholarship = get_object_or_404(Scholarship, pk=pk)

    # Prevent duplicate application
    Application.objects.get_or_create(
        student=request.user,
        scholarship=scholarship
    )

    return redirect('scholarship_list')