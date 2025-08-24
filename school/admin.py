from django.contrib import admin
from .models import *

admin.site.register(Student)
admin.site.register(Enrollment)

admin.site.register(Department)
admin.site.register(Course)

# Register your models here.
