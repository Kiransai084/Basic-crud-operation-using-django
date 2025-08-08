"""
URL configuration for curdoperation project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from application import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('form',views.student_form,name="home"),
    path('update/<int:pk>',views.update,name="Update"),
    path('delete/<int:pk>',views.delete,name="Delete"),
    path('',views.register,name="register"),
    path('login',views.login,name="login"),
    path('export-student-info/', views.export_student_information_report, name='export_student_info'),
    path('tasklist',views.tasklist,name='api-overview'),
    path('taskdetail/<int:pk>',views.taskdetail,name='taskdetail'),
    path('taskcreate',views.taskcreate,name='taskcreate')
]
