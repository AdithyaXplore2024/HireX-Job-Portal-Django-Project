from django.shortcuts import render, redirect, get_object_or_404
from .models import Job
from .forms import JobApplicationForm

def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            return redirect('application_success') 
    else:
        form = JobApplicationForm(user=request.user)

    return render(request, 'apply_job.html', {'form': form, 'job': job})

def list_jobs(request):
    jobs = Job.objects.all()
    return render(request, 'job_list.html', {'jobs': jobs})