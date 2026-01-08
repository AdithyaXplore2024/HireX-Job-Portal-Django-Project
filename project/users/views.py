from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, get_user_model
from django.contrib import messages
from django.http import JsonResponse
from .forms import JobSeekerForm,EditProfileForm, ContactForm
from jobs.models import Job, HiddenJob
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()

def register_jobseeker(request):
    if request.method == "POST":
        form = JobSeekerForm(request.POST, request.FILES)

        username = request.POST.get('username')
        email = request.POST.get('email')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists! Choose another one.")
            return redirect('register_jobseeker')

        if form.is_valid():
            user = form.save()
            login(request, user)  
            messages.success(request, "Registration successful! Welcome 🎉")
            return redirect('home')  
        else:
            print(form.errors)
            messages.error(request, "Registration failed! Please check your inputs.")

    else:
        form = UserCreationForm()
    
    return render(request, 'register_jobseeker.html', {'form': form})




def check_username(request):
        username = request.GET.get('username', None)
        if username and User.objects.filter(username=username).exists():
            return JsonResponse({'exists': True})
        return JsonResponse({'exists': False})


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful! 🎉")
            return redirect("home")
        else:
            messages.error(request, "Invalid username or password! Try again.")
    
    return render(request, "login.html")



def home(request):
    hidden_jobs = HiddenJob.objects.filter(user=request.user).values_list('job_id', flat=True)
    jobs = Job.objects.exclude(id__in=hidden_jobs)
    return render(request, 'home.html', {'jobs': jobs})

def landing_page(request):
    return render(request, 'landing.html')

@login_required
def edit_profile(request):
    user = request.user  

    if request.method == "POST":
        form = EditProfileForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("home")  
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = EditProfileForm(instance=user)  

    return render(request, "edit_profile.html", {"form": form})

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    return render(request, 'job_detail.html', {'job': job})

@login_required
def hide_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    HiddenJob.objects.get_or_create(user=request.user, job=job)
    return redirect('home')
def application_success(request):
    return render(request, 'application_success.html')
    
def contact_us(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you for reaching out. We'll get back to you soon!")
            return redirect('contact_us')
    else:
        form = ContactForm()
    return render(request, 'contact_us.html', {'form': form})