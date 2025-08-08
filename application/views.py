from django.shortcuts import render,redirect
from application.models import studentinformation
from .forms import studentforms













from rest_framework.decorators import api_view
from rest_framework.response import Response 
from .serialization import Taskserializer

from django.contrib.auth.models import User
from django.contrib import auth


#forms....... and display the data

def student_form(request):
    if request.method == 'POST':
        form = studentforms(request.POST,request.files)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = studentforms()
    
    x = studentinformation.objects.all()
        
    
    return render(request, 'stundentform.html', {'form' : form,'x':x})


#for update.....

def update(request, pk):
    model = studentinformation.objects.get(id=pk)
    form = studentforms(instance=model)
    
    if request.method == "POST":
        form = studentforms(request.POST, instance=model)
        if form.is_valid():
            form.save()
            return redirect('home')
    
    return render(request, 'update.html', {'up': form})

#for delete....

def delete(request,pk):
    model=studentinformation.objects.get(id=pk)
    model.delete()
    return redirect('home')   
            


# Create your views here.
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password']
        password2 = request.POST['password2']

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                print("User Exists, please try new username")
                return redirect('register')
            else:
                if User.objects.filter(email=email).exists():
                    print("Email is already exists, please try another")
                    return redirect('register')
                else:
                    user = User.objects.create_user(username=username, email=email,password=password1)
                    user.save()
                    return redirect('login')
        else:
            print("Password is not matching")
            return redirect("register")
    else:
        return render(request, 'register.html')

# Login page
def login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            print("Login Successfully...!")
            return redirect('showProducts')
        else:
            print("Invalid Credentials")
            return redirect('login')
    else:
        return render(request, 'login.html')

# Logout page

def logout(request):
    if request.method == 'POST':
        auth.logout(request)
        print("Logout From website....")
        return redirect('login')
    
    
# views.py
import csv
from django.http import HttpResponse
from .models import studentinformation

def export_student_information_report(request):
    # Query all student information
    students = studentinformation.objects.all()

    # Create an HTTP response with the proper content type for CSV files
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="student_information_report.csv"'

    # Create a CSV writer object and write the header row
    writer = csv.writer(response)
    writer.writerow(['Name', 'Email', 'Password'])  # CSV header

    # Loop through the students and write each one to the CSV
    for student in students:
        writer.writerow([student.name, student.email, student.password])

    return response









#serializations


@api_view(['GET'])
def tasklist(request):
    task=studentinformation.objects.all()
    serializer = Taskserializer(task,many=True)
    return Response(serializer.data)


@api_view(['GET'])
def taskdetail(request,pk):
    task=studentinformation.objects.get(id=pk)
    serializer= Taskserializer(task,many=False)
    return Response(serializer.data)


@api_view(['POST'])
def taskcreate(request):
    serializer =Taskserializer(data=request.data)
      
      
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

# @api_view(['POST'])
# def taskupdate(request,pk):
#   task =studentinformation.objects.get(id=pk)
#   serializer =Taskserializer(instance=task,data=request.data)
#   if serializer.is_valid():
#       serializer.save()
#   return Response



