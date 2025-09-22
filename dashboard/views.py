from django.shortcuts import render

def home(request):
    return render(request, 'home.html', {'Michael Udoye': 'Michael Udoye'})

def about(request):
    return render(request, 'about.html')
