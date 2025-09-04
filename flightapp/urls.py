from django.urls import path
from flightapp.views import FlightList      

urlpatterns = [
    path('flights/', FlightList.as_view()),
 
]