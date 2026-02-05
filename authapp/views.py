from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# from .forms import RegistrationForm


# def register_views(request):
#     if request.method == 'POST':
#         form = RegistrationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             messages.success(request, 'Registration Successful')
#             return redirect('dashboard')
#         else:
#             messages.error(request, 'Registration Failed. Please correct the errors below.')
#             return render(request, 'register.html', {'form': form})
#     else:
#         form = RegistrationForm()
#     return render(request, 'register.html', {'form': form})

# def login_views(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             messages.success(request, 'Login Successful')
#             return redirect('dashboard')
#         else:
#             messages.error(request, "Invalid username or password")
#     return render(request, 'login.html')

# def logout_views(request):
#     logout(request)
#     messages.success(request, 'You have been logged out')
#     return redirect('login')

# @login_required(login_url='login')
# def dashboard_views(request):
#     return render(request, 'dashboard.html')

from .forms import ProfileForm
from .models import Profile

def upload_views(request):
    if request.method=='POST':
        form = ProfileForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages. success(request,"pic")
            return redirect('profile')
        else:
            messages.error(request,'Error')
    else:
        form =ProfileForm()
        return render(request,'upload.html',{'form':form})
def profile_views(request):
    profile= Profile.objects.all()
    return render(request,'profile.html',{'profile':profile})