from django.contrib import admin

from application.models import studentinformation

class student_reg(admin.ModelAdmin):
    list_display=["name","email","password"]
admin.site.register(studentinformation,student_reg)

