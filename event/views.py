from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def get_venue(request):
    venues = Venue.objects.all()
    serializer = VenueSerializer(venues, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_organizer(request):
    organizers = Organizer.objects.all()
    serializer = OrganizerSerializer(organizers, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_event(request):
    events = Event.objects.all()
    serializer = EventSerializer(events, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_attendee(request):
    attendees = Attendee.objects.all()
    serializer = AttendeeSerializer(attendees, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['GET'])
def get_registration(request):
    registrations = Registration.objects.all()
    serializer = RegistrationSerializer(registrations, many = True)
    return Response({
        'data': serializer.data
    }, status=200)

@api_view(['POST'])
def create_venue(request):
    serializer = VenueSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Venue created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_attendee(request):
    serializer = AttendeeSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Attendee created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_organizer(request):
    serializer = OrganizerSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Organizer created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_event(request):
    serializer = EventSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Event created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_registration(request):
    serializer = RegistrationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Registration created successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def update_attendee(request, pk):
    try:
        attendee = Attendee.objects.get(pk=pk)
    except Attendee.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Attendee not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = AttendeeSerializer(attendee, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Attendee updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_registration(request, pk):
    try:
        registration = Registration.objects.get(pk=pk)
    except Registration.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Registration not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = RegistrationSerializer(registration, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Registration updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_event(request, pk):
    try:
        event = Event.objects.get(pk=pk)
    except Event.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Event not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = EventSerializer(event, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Event updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  


@api_view(['PATCH'])
def update_organizer(request, pk):
    try:
        organizer = Organizer.objects.get(pk=pk)
    except Organizer.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Organizer not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = OrganizerSerializer(organizer, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Organizer updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  

@api_view(['PATCH'])
def update_venue(request, pk):
    try:
        venue = Venue.objects.get(pk=pk)
    except Venue.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Venue not found'
        }, status = status.HTTP_404_NOT_FOUND)
    serializer = VenueSerializer(venue, data=request.data, partial = True)

    if serializer.is_valid():
        serializer.save()
        return Response({
            'status': True,
            'message':'Venue updated successfully', 
            'data': serializer.data
            }, status= status.HTTP_201_CREATED)
    else: 
        return Response({
            'status': False,
            'message': 'Validation failed',
            'errors': serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)  


@api_view(['DELETE'])
def delete_organizer(request, pk):
    try:
        organizer = Organizer.objects.get(pk=pk)
        organizer.delete()
        return Response({
            'status': True,
            'message':'Organizer deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Organizer.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Organizer not found'
        }, status = status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_event(request, pk):
    try:
        event = Event.objects.get(pk=pk)
    except Event.DoesNotExist:
        return Response({"error": "Event not found"}, status=status.HTTP_404_NOT_FOUND)

    related_registrations_count = Registration.objects.filter(event=event).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_registrations_count > 0 and not confirm:
        return Response({
            "warning": f"This event has {related_registrations_count} registration(s). Deleting this event will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    event.delete()
    return Response({"message": "Event and related registrations deleted."}, status=status.HTTP_204_NO_CONTENT)

@api_view(['DELETE'])
def delete_venue(request, pk):
    try:
        venue = Venue.objects.get(pk=pk)
        venue.delete()
        return Response({
            'status': True,
            'message':'Venue deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Venue.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Venue not found'
        }, status = status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_registration(request, pk):
    try:
        registration = Registration.objects.get(pk=pk)
        registration.delete()
        return Response({
            'status': True,
            'message':'Registration deleted successfully', 
            }, status= status.HTTP_201_CREATED)
    except Registration.DoesNotExist:
        return Response({
            'status': False,
            'message': 'Registration not found'
        }, status = status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
def delete_attendee(request, pk):
    try:
        attendee = Attendee.objects.get(pk=pk)
    except Attendee.DoesNotExist:
        return Response({"error": "Attendee not found"}, status=status.HTTP_404_NOT_FOUND)

    related_registrations_count = Registration.objects.filter(attendee=attendee).count()
    confirm = request.query_params.get('confirm', 'false').lower() == 'true'

    if related_registrations_count > 0 and not confirm:
        return Response({
            "warning": f"This attendee has {related_registrations_count} registration(s). Deleting this attendee will also delete them. Add '?confirm=true' to confirm."
        }, status=status.HTTP_400_BAD_REQUEST)

    attendee.delete()
    return Response({"message": "Attendee and related registrations deleted."}, status=status.HTTP_204_NO_CONTENT)