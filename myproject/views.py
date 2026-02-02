from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard/index.html')

def profile(request):
    return render(request, 'dashboard/profile.html')

def sign_in(request):
    return render(request, 'authentication/sign-in.html')

def sign_up(request):
    return render(request, 'authentication/sign-up.html')

def forgot_password(request):
    return render(request, 'authentication/forgot-password.html')

def starter(request):
    return render(request, 'pages/starter.html')
