from .models import *
from rest_framework import serializers
class VenueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Venue
        fields= '__all__'

class OrganizerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organizer
        fields= '__all__'

class EventSerializer(serializers.ModelSerializer):
    venue = VenueSerializer(read_only=True)
    venue_id= serializers.PrimaryKeyRelatedField(
        queryset=Venue.objects.all(),
        source ='venue',
        write_only=True
    )
    organizer = OrganizerSerializer(read_only=True)
    organizer_id=  serializers.PrimaryKeyRelatedField(
        queryset=Organizer.objects.all(),
        source ='organizer',
        write_only=True
    )
    class Meta:
        model = Event
        fields= '__all__'
    def get_available_slots(self, obj):
        confirmed = Registration.objects.filter(event=obj, status='confirm').count()
        return obj.venue.capacity - confirmed


class AttendeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendee
        fields= '__all__'

class RegistrationSerializer(serializers.ModelSerializer):
    event = EventSerializer(read_only=True)
    event_id= serializers.PrimaryKeyRelatedField(
        queryset=Event.objects.all(),
        source ='event',
        write_only=True
    )
    attendee = AttendeeSerializer(read_only=True)
    attendee_id=  serializers.PrimaryKeyRelatedField(
        queryset=Attendee.objects.all(),
        source ='attendee',
        write_only=True
    )
    class Meta:
        model = Registration
        fields= '__all__'
        
    # checking venue capacity when creating registrations, if registration exceeds the venue capacity, we get error.
    def validate(self, data):
        event = data.get('event')
        
        if event is None:
            return data
        
        # checking venue capacity when creating registrations, if registration exceeds the venue capacity, we get error.
        confirmed_count = Registration.objects.filter(
            event=event, status='confirmed'
        ).count()

        #this will help checck for duplicate registration of same attendee in the same event
        attendee= data['attendee']
        if Registration.objects.filter(event = event, attendee= attendee).exists():
            raise serializers.ValidationError("This attendee is already registered for this event.")

        if confirmed_count >= event.venue.capacity:
            raise serializers.ValidationError("This event has reached full capacity.")

        return data
