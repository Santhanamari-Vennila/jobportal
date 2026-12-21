from django.shortcuts import render, redirect, get_object_or_404
from .models import Job, Application

def joblist(request):
    jobs = Job.objects.all().order_by('-created_at')
    return render(request, 'joblist.html', {'jobs': jobs})

def jobdetail(request, id):
    job = get_object_or_404(Job, id=id)
    applied = False
    if request.session.get('role') == 'jobseeker':
        applied = Application.objects.filter(job=job, seeker_id=request.session['user_id']).exists()
    return render(request, 'jobdetail.html', {'job': job, 'applied': applied})

def addjob(request):
    if request.session.get('role') != 'company':
        return redirect('getlogin')
    return render(request, 'addjob.html')

def addjobprocess(request):
    if request.session.get('role') != 'company' or request.method != 'POST':
        return redirect('getlogin')
    Job.objects.create(
        company_id=request.session['user_id'],
        title=request.POST.get('title'),
        location=request.POST.get('location'),
        salary=request.POST.get('salary'),
        description=request.POST.get('description'),
    )
    return redirect('companyjobs')

def companyjobs(request):
    if request.session.get('role') != 'company':
        return redirect('getlogin')
    jobs = Job.objects.filter(company_id=request.session['user_id'])
    return render(request, 'companyjobs.html', {'jobs': jobs})

def applicants(request, id):
    if request.session.get('role') != 'company':
        return redirect('getlogin')
    job = get_object_or_404(Job, id=id, company_id=request.session['user_id']) 
    applications = Application.objects.filter(job=job)
    return render(request, 'applicants.html', {'job': job, 'applications': applications})

def applyprocess(request, id):
    if request.session.get('role') != 'jobseeker' or request.method != 'POST':
        return redirect('getlogin')
    job = get_object_or_404(Job, id=id)
    resume = request.FILES.get('resume')

    Application.objects.get_or_create(job=job, seeker_id=request.session['user_id'], defaults={'resume': resume})
    return redirect('myapplications')

def myapplications(request):
    if request.session.get('role') != 'jobseeker':
        return redirect('getlogin')
    applications = Application.objects.filter(seeker_id=request.session['user_id'])
    return render(request, 'myapplications.html', {'applications': applications})

def updatestatus(request, id, status):
    if request.session.get('role') != 'company' or request.method != 'POST':
        return redirect('getlogin')
    if status not in ('accepted', 'rejected'):
        return redirect('companyjobs')
    application = get_object_or_404(Application, id=id, job__company_id=request.session['user_id'])
    application.status = status
    application.save()
    return redirect('applicants', id=application.job.id)

def editjob(request, id):
    if request.session.get('role') != 'company':
        return redirect('getlogin')
    job = get_object_or_404(Job, id=id, company_id=request.session['user_id'])  
    return render(request, 'editjob.html', {'job': job})

def editjobprocess(request, id):
    if request.session.get('role') != 'company' or request.method != 'POST':
        return redirect('getlogin')
    job = get_object_or_404(Job, id=id, company_id=request.session['user_id']) 
    job.title = request.POST.get('title')
    job.location = request.POST.get('location')
    job.salary = request.POST.get('salary')
    job.description = request.POST.get('description')
    job.save()
    return redirect('companyjobs')

def deletejob(request, id):
    if request.session.get('role') != 'company' or request.method != 'POST':
        return redirect('getlogin')
    get_object_or_404(Job, id=id, company_id=request.session['user_id']).delete()
    return redirect('companyjobs')