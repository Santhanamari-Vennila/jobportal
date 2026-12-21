from django.shortcuts import render,redirect
from .models import User
from job.models import Job
# Create your views here.

def getHome(request):
    # return render(request,'home.html')
    
    return render(request, "home.html", {
        'featured_jobs': Job.objects.all().order_by('-created_at')[:6],
        'total_jobs': Job.objects.count(),
        'total_companies': User.objects.filter(role='company').count(),
        'total_students': User.objects.filter(role='jobseeker').count(),
    })

def getregister(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        upass = request.POST.get('password')
        urole = request.POST.get('role')

        if User.objects.filter(username = uname).exists():
            return render(request, 'register.html', {'error' : 'Username already exists'})

        User.objects.create(
            username=uname,
            password=upass,
            role=urole
        )
        return redirect('getlogin')

        # if urole == 'company':
        #     return render(request, 'company.html')
        # else:
        #     return render(request, 'home.html')

    return render(request, 'register.html')


def getloginprocess(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        upass = request.POST.get('password')

        user = User.objects.filter(username=uname, password=upass).first()
        if user:
            request.session['user_id'] = user.id
            request.session['username'] = user.username
            request.session['role'] = user.role
            if user.role == 'company':
                return redirect('companyhome')
            return redirect('getHome')

        return render(request, 'login.html', {'error': 'Wrong username or password'})
    return redirect('getlogin')



def getlogin(request):
    return render(request, 'login.html')

def companyhome(request):
    if request.session.get('role') != 'company':
        return redirect('getlogin')
    return render(request, 'company.html')

def getlogout(request):
    request.session.flush()
    return redirect('getHome')


