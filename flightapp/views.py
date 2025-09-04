from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response        
from .serialisers import FlightSerializer
from .models import Flight

# Create your views here.
class FlightList(APIView):
    def get(self, request):
        flights = Flight.objects.all()
        serializer = FlightSerializer(flights, many=True)
        return Response(serializer.data)                    
    def post(self, request):
        serializer = FlightSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
