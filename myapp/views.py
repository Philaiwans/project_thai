from django.shortcuts import render, redirect
from .models import JobPost
from .forms import JobPostForm

def job_list(request):
    jobs = JobPost.objects.all().order_by('-created_at')
    return render(request, 'myapp/job_list.html', {'jobs': jobs})

def job_create(request):
    if request.method == "POST":
        form = JobPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobPostForm()
    return render(request, 'myapp/job_create.html', {'form': form})
