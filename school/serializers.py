from .models import *
from rest_framework import serializers



class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields= '__all__'

class CourseSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    department_id= serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source ='department',
        write_only=True
        )    
    class Meta:
        model = Course
        fields= '__all__'

class StudentSerializer(serializers.ModelSerializer):
    department = DepartmentSerializer(read_only=True)
    department_id= serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        source ='department',
        write_only=True
        )  
    class Meta:
        model = Student
        fields= '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)
    student_id= serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(),
        source ='student',
        write_only=True
    )
    course = CourseSerializer(read_only=True)
    course_id=  serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source ='course',
        write_only=True
    )
    class Meta:
        model = Enrollment
        fields= '__all__'
