from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q   # ✅ fix for filters
from .models import Job, JobApplicant
from django import forms


class JobApplyForm(forms.ModelForm):
    class Meta:
        model = JobApplicant
        fields = ["resume"]


def job_list(request):
    query = request.GET.get("q")
    jobs = Job.objects.all()
    if query:
        jobs = jobs.filter(
            Q(job_title__icontains=query) |
            Q(job_description__icontains=query) |
            Q(location__icontains=query)
        )
    return render(request, "jobs/job_list.html", {"jobs": jobs})


@login_required
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    form = JobApplyForm()


    if request.method == "POST" and not request.user.is_staff:
        form = JobApplyForm(request.POST, request.FILES)
        if form.is_valid():
            JobApplicant.objects.create(
                user=request.user,
                job=job,
                resume=form.cleaned_data["resume"]
            )
            return redirect("job_list")

    applicants = JobApplicant.objects.filter(job=job) if request.user.is_staff else None

    return render(request, "jobs/job_detail.html", {"job": job, "form": form, "applicants": applicants})


class JobUpdateView(UpdateView):
    model = Job
    fields = ["job_title", "job_description", "min_offer", "max_offer", "location"]
    template_name = "jobs/job_update.html"
    success_url = reverse_lazy("job_list")


class JobDeleteView(DeleteView):
    model = Job
    template_name = "jobs/job_delete.html"
    success_url = reverse_lazy("job_list")
