from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def get_product(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['POST'])
def create_product(request):
    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Product created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
def update_product(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Product not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(product, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Product updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['DELETE'])
def delete_product(request, pk):
    try:
        product = Product.objects.get(pk=pk)
        product.delete()
        return Response({
            'status': True,
            'message':'Product deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Product.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Product not found'
        }, status = status.HTTP_404_NOT_FOUND)
#brand
@api_view(['GET'])
def get_brand(request):
    brands = Brand.objects.all()
    serializer = BrandSerializer(brands, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['POST'])
def create_brand(request):
    serializer = BrandSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Brand created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def update_brand(request, pk):
    try:
        brand = Brand.objects.get(pk=pk)
    except Brand.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Brand not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = BrandSerializer(brand, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Brand updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST) 
#to delete a brand we get a warning if the products related to it will also be deleted
@api_view(['GET'])
def delete_brand_warning(request, pk):
    try:
        brand = Brand.objects.get(pk=pk)
        linked_products_count = Product.objects.filter(brand=brand).count()

        return Response({
            'status': True,
            'message': f"Brand '{brand.name}' is linked to {linked_products_count} product(s).",
            'brand_id': brand.id,
            'products_to_be_deleted': linked_products_count
        }, status=200)

    except Brand.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Brand not found.'
        }, status=404)

@api_view(['DELETE'])
def delete_brand(request, pk):
    try:
        brand = Brand.objects.get(pk=pk)
        linked_products_count = Product.objects.filter(brand=brand).count()
        brand_name = brand.name

        brand.delete()

        return Response({
            'status': True,
            'message': f"Brand '{brand_name}' deleted.",
            'deleted_products_count': linked_products_count
        }, status=200)

    except Brand.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Brand not found.'
        }, status=404)


#category
@api_view(['GET'])
def get_category(request):
    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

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
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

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









