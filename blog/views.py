from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.throttling import UserRateThrottle
from rest_framework import status
# Create your views here.
@throttle_classes([UserRateThrottle])
@api_view(['GET'])
def get_category(request):
    categorys = Category.objects.all()
    serializer = CategorySerializer(categorys, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_author(request):
    authors = Author.objects.all()
    serializer = AuthorSerializer(authors, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_post(request):
    posts = Post.objects.all()
    serializer = PostSerializer(posts, many = True)
    return Response({
        'data': serializer.data
    }, status=200)


@api_view(['POST'])
def create_author(request):
    serializer = AuthorSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Author created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def create_category(request):
    serializer = CategorySerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Category created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def create_post(request):
    serializer = PostSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Post created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def update_author(request, pk):
    try:
        author = Author.objects.get(pk=pk)
    except Author.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Author not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = AuthorSerializer(author, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Author updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_200_OK)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  


@api_view(['PATCH'])
def update_category(request, pk):
    try:
        category = Category.objects.get(pk=pk)
    except Category.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Category not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = CategorySerializer(category, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Category updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_200_OK)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_post(request, pk):
    try:
        post = Post.objects.get(pk=pk)
    except Post.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Post not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = PostSerializer(post, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Post updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_200_OK)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  


@api_view(['DELETE'])
def delete_post(request, pk):
    try:
        post = Post.objects.get(pk=pk)
        post.delete()
        return Response({
            'status': True,
            'message':'Post deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Post.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Post not found'
        }, status = status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_category(request, pk):
    try:
        category = Category.objects.get(pk=pk)
        category.delete()
        return Response({
            'status': True,
            'message':'Category deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Category.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Category not found'
        }, status = status.HTTP_404_NOT_FOUND)


@api_view(['DELETE'])
def delete_author(request, pk):
    try:
        author = Author.objects.get(pk=pk)
    except Author.DoesNotExist:
        return Response({"error": "Author not found"}, status=status.HTTP_404_NOT_FOUND)

    related_posts_count = Post.objects.filter(author=author).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_posts_count > 0 and not confirm:
        return Response({
            "warning": f"This author has {related_posts_count} post(s). Deleting this author will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    author.delete()
    return Response({"message": "Author and related posts deleted."}, status=status.HTTP_204_NO_CONTENT)
