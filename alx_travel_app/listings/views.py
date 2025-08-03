from rest_framework import viewsets
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer

class ListingViewSet(viewsets.ModelViewSet):
    """
    Un ViewSet pour la visualisation et l'édition des annonces.
    """
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer

class BookingViewSet(viewsets.ModelViewSet):
    """
    Un ViewSet pour la visualisation et l'édition des réservations.
    """
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer