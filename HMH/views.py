# HMH/views.py

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import*
from .serializers import*


# ------------------- ROOMS API ------------------------
@api_view(['GET', 'POST'])
def get_rooms(request):

    if request.method == 'POST':
        serializer = RoomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # GET request
    rooms = Room.objects.all()
    serializer = RoomSerializer(rooms, many=True)
    return Response(serializer.data)



# ------------------- GUEST API ------------------------
@api_view(['GET', 'POST'])
def get_guest(request):

    if request.method == 'POST':
        serializer = GuestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # GET request
    guests = Guest.objects.all()          # <-- FIXED
    serializer = GuestSerializer(guests, many=True)
    return Response(serializer.data)
    
@api_view(['GET','POST'])
def get_reservations(request):
    if request.method=="POST":
      serializer=ReservationSerializer(data=request.data)
      if serializer.is_valid():
        serializer.save()
        return Response(serializer.error,status=status.HTTP_201_CREATED)
      return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)
    reser=Reservation.objects.all()
    serializer=ReservationSerializer(reser,many=True)
    return Response(serializer.data)