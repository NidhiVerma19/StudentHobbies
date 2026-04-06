from django.shortcuts import render
from myapp.models import modelView

# Create your views here.


def home(request):
    return render(request, 'home.html')

from django.shortcuts import render, redirect

# Temporary storage (later we will use database)
students = []

def home(request):
    return render(request, 'home.html')


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')
        hobbies = request.POST.get('hobbies')  # multiple values
        
        modelView.objects.create(name=name,age=age,hobbies=hobbies)
        

 

        return redirect('home')  # after submit go to home

    return render(request, 'add.html')

def view_students(request):
    query=request.GET.get('search')
    if query:
        all_data=modelView.objects.filter(name__icontains=query)
    else:    
        all_data=modelView.objects.all()
    context={'all_data':all_data}
    return render(request, 'view.html',context)

