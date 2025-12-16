from django.shortcuts import render,redirect

# Create your views here.
from django.core.mail import send_mail
from app.forms import *
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib.auth import authenticate,login,logout
from django.urls import reverse
from django.contrib import messages

from django.contrib.auth.decorators import login_required



def home(request):
    if request.session.get('username'):
        username=request.session.get('username')
        d={'username':username}
        return render(request,'home.html',d)
    return render(request,'home.html')

def registration(request):
    EUMFO=UserMF()
    EPMFO=ProfileMF()
    d={'EUMFO':EUMFO,'EPMFO':EPMFO}

    if request.method=='POST' and request.FILES:
        NMUMFDO=UserMF(request.POST) 
        NMPMFDO=ProfileMF(request.POST,request.FILES)
        if NMUMFDO.is_valid() and NMPMFDO.is_valid():
           MUMFDO=NMUMFDO.save(commit=False)
           pw=NMUMFDO.cleaned_data['password']
           MUMFDO.set_password(pw)
           MUMFDO.save()
           MPMFDO=NMUMFDO.save(commit=False)
           MUMFDO.username=MUMFDO
           MPMFDO.save()

           send_mail('Registration',
                      'Reg is success',
                      'ksnehalatha1608@gmail.com',
                      [MUMFDO.email],
                      fail_silently=False
                      )
        else:
            return HttpResponse('registration successful')
        return HttpResponse('invalid data')
           

    return render(request,'registration.html',d)

def dummy(request):
    return render(request,'dummy.html')
def user_login(request):
    if request.method=='POST':
        username=request.POST['un']
        password=request.POST['pw']
        user=authenticate(username=username,password=password)

        if user and user.is_active:
            login(request,user)
            request.session['username']=username
            return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('u r not an authenticated user')
    return render(request,'user_login.html')

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))

@login_required
def display_details(request):
    UO = request.user
    PO, created = Profile.objects.get_or_create(username=UO)

    d = {'UO': UO, 'PO': PO}
    return render(request, 'display_details.html', d)


@login_required
def change_password(request):
    if request.method=='POST':
      LUN=request.session.get('username')
      UO=User.objects.get(username=LUN)
      np=request.POST['np']
      UO.set_password(np)
      UO.save()
      return HttpResponse('password is changed')
    return render(request,'change_password.html')


def forgot_password(request):
    if request.method == 'POST':
        un = request.POST['un']
        pw = request.POST['fp']     # fp matches your HTML name

        LUO = User.objects.filter(username=un)

        if LUO:
            UO = LUO[0]
            UO.set_password(pw)
            UO.save()
            return redirect('user_login')

        else:
            return redirect('forgot_password')

    return render(request, 'forgot_password.html')

    


    
