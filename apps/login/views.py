from django.shortcuts import render, redirect 
from django.contrib.auth.models import User

# Create your views here.
def index(request):
    return render(request, 'index.html')

def novo_usuario(request):
    if request.method =='POST':
        first_name = request.POST.get('first_name','').strip().title()
        last_name = request.POST.get('last_name','').strip().title()
        username = request.POST.get('username','').strip()
        password = request.POST.get('password','')
        confirm_password = request.POST.get('confirm_password','')
    return render(request, 'novo_usuario.html')
