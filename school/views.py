from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def get_student(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many = True)
    return Response({
        'data': serializer.data
    }, status=200)


@api_view(['POST'])
def create_student(request):
    serializer = StudentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Student created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_enrollment(request):
    enrollments = Enrollment.objects.all()
    serializer = EnrollmentSerializer(enrollments, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_department(request):
    departments = Department.objects.all()
    serializer = DepartmentSerializer(departments, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_course(request):
    courses = Course.objects.all()
    serializer = CourseSerializer(courses, many = True)
    return Response({
        'data': serializer.data
    }, status=200)    

@api_view(['POST'])
def create_enrollment(request):
    serializer = EnrollmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Enrollment created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_course(request):
    serializer = CourseSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Course created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_department(request):
    serializer = DepartmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Department created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)            



@api_view(['PATCH'])
def update_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Student not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = StudentSerializer(student, data=request.data, partial = True)
    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Student updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

   
@api_view(['DELETE'])
def delete_student(request, pk):
    try:
        student = Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)

    related_enrollments_count = Enrollment.objects.filter(student=student).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_enrollments_count > 0 and not confirm:
        return Response({
            "warning": f"This student has {related_enrollments_count} enrollment(s). Deleting this student will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    student.delete()
    return Response({"message": "Student and related enrollments deleted."}, status=status.HTTP_204_NO_CONTENT)


@api_view(['PATCH'])
def update_enrollment(request, pk):
    try:
        enrollment = Enrollment.objects.get(pk=pk)
    except Enrollment.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Enrollment not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = EnrollmentSerializer(enrollment, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Enrollment updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['DELETE'])
def delete_enrollment(request, pk):
    try:
        enrollment = Enrollment.objects.get(pk=pk)
        enrollment.delete()
        return Response({
            'status': True,
            'message':'Enrollment deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Enrollment.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Enrollment not found'
        }, status = status.HTTP_404_NOT_FOUND)

@api_view(['PATCH'])
def update_course(request, pk):
    try:
        course = Course.objects.get(pk=pk)
    except Course.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Course not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = CourseSerializer(course, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Course updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['DELETE'])
def delete_course(request, pk):
    try:
        course = Course.objects.get(pk=pk)
    except Course.DoesNotExist:
        return Response({"error": "Course not found"}, status=status.HTTP_404_NOT_FOUND)

    related_enrollments_count = Enrollment.objects.filter(course=course).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_enrollments_count > 0 and not confirm:
        return Response({
            "warning": f"This course has {related_enrollments_count} enrollment(s). Deleting this course will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    course.delete()
    return Response({"message": "Course and related enrollments deleted."}, status=status.HTTP_204_NO_CONTENT)


@api_view(['PATCH'])
def update_department(request, pk):
    try:
        department = Department.objects.get(pk=pk)
    except Department.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Department not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = DepartmentSerializer(department, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Department updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['DELETE'])
def delete_department(request, pk):
    try:
        department = Department.objects.get(pk=pk)
    except Department.DoesNotExist:
        return Response({"error": "Department not found"}, status=status.HTTP_404_NOT_FOUND)

    related_courses_count = Course.objects.filter(department=department).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_courses_count > 0 and not confirm:
        return Response({
            "warning": f"This department has {related_courses_count} course(s). Deleting this department will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    department.delete()
    return Response({"message": "Department and related courses deleted."}, status=status.HTTP_204_NO_CONTENT)


            