from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
# Create your views here.
@api_view(['GET'])
def get_book(request):
    books = Book.objects.all()
    serializer = BookSerializer(books, many = True)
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
def get_publisher(request):
    publishers = Publisher.objects.all()
    serializer = PublisherSerializer(publishers, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_member(request):
    members = Member.objects.all()
    serializer = MemberSerializer(members, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_borrowing(request):
    borrowings = Borrowing.objects.all()
    serializer = BorrowingSerializer(borrowings, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['POST'])
def create_book(request):
    serializer = BookSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Book created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_publisher(request):
    serializer = PublisherSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Publisher created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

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
def create_member(request):
    serializer = MemberSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Member created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_borrowing(request):
    serializer = BorrowingSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Borrowing created successfully', 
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
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_publisher(request, pk):
    try:
        publisher = Publisher.objects.get(pk=pk)
    except Publisher.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Publisher not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = PublisherSerializer(publisher, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Publisher updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_member(request, pk):
    try:
        member = Member.objects.get(pk=pk)
    except Member.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Member not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = MemberSerializer(member, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Member updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_borrowing(request, pk):
    try:
        borrowing = Borrowing.objects.get(pk=pk)
    except Borrowing.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Borrowing not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = BorrowingSerializer(borrowing, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Borrowing updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_book(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Book not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = BookSerializer(book, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Book updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['DELETE'])
def delete_borrowing(request, pk):
    try:
        borrowing = Borrowing.objects.get(pk=pk)
        borrowing.delete()
        return Response({
            'status': True,
            'message':'Borrowing deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Borrowing.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Borrowing not found'
        }, status = status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_book(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

    related_borrowings_count = Borrowing.objects.filter(book=book).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_borrowings_count > 0 and not confirm:
        return Response({
            "warning": f"This book has {related_borrowings_count} borrowing(s). Deleting this book will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    book.delete()
    return Response({"message": "Book and related borrowings deleted."}, status=status.HTTP_204_NO_CONTENT)

@api_view(['DELETE'])
def delete_member(request, pk):
    try:
        member = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

    related_borrowings_count = Borrowing.objects.filter(member=member).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_borrowings_count > 0 and not confirm:
        return Response({
            "warning": f"This member has {related_borrowings_count} borrowing(s). Deleting this member will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    member.delete()
    return Response({"message": "Book and related borrowings deleted."}, status=status.HTTP_204_NO_CONTENT)

@api_view(['DELETE'])
def delete_author(request, pk):
    try:
        author = Author.objects.get(pk=pk)
    except Author.DoesNotExist:
        return Response({"error": "Author not found"}, status=status.HTTP_404_NOT_FOUND)

    related_books = Book.objects.filter(author=author)
    related_borrowings_count = Borrowing.objects.filter(book__in=related_books).count()

    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if (related_books.exists() or related_borrowings_count > 0) and not confirm:
        return Response({
            "warning": f"This author has {related_books.count()} book(s) and {related_borrowings_count} borrowing(s). "
                       f"Deleting this author will delete all related data. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    author.delete()
    return Response({"message": "Author and related data deleted."}, status=status.HTTP_204_NO_CONTENT)

@api_view(['DELETE'])
def delete_publisher(request, pk):
    try:
        publisher = Publisher.objects.get(pk=pk)
    except Publisher.DoesNotExist:
        return Response({"error": "Publisher not found"}, status=status.HTTP_404_NOT_FOUND)

    related_books = Book.objects.filter(publisher=publisher)
    related_borrowings_count = Borrowing.objects.filter(book__in=related_books).count()

    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if (related_books.exists() or related_borrowings_count > 0) and not confirm:
        return Response({
            "warning": f"This publisher has {related_books.count()} book(s), and {related_borrowings_count} borrowing(s). "
                       f"Deleting this publisher will delete all of them. Add '?confirm=true' to confirm deletion."
        }, status=status.HTTP_400_BAD_REQUEST)

    publisher.delete()
    return Response({"message": "Publisher and related data deleted."}, status=status.HTTP_204_NO_CONTENT)
