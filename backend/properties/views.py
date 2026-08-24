from django.contrib.gis.geos import Point
from django.contrib.gis.measure import D
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.gis.geos import Polygon
from .models import Property, PropertyImage
from .serializers import PropertySerializer, PropertyDetailSerializer, PropertyImageUploadSerializer


class PropertyListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = PropertySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        queryset = Property.objects.all()
        params = self.request.query_params

        property_type = params.get('property_type')
        if property_type:
            queryset = queryset.filter(property_type=property_type)

        min_price = params.get('min_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)

        max_price = params.get('max_price')
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        min_lng = params.get('min_lng')
        min_lat = params.get('min_lat')
        max_lng = params.get('max_lng')
        max_lat = params.get('max_lat')

        if all([min_lng, min_lat, max_lng, max_lat]):
            bbox = Polygon.from_bbox((
                float(min_lng), float(min_lat),
                float(max_lng), float(max_lat),
            ))
            queryset = queryset.filter(location__within=bbox)
        center_lat = params.get('center_lat')
        center_lng = params.get('center_lng')
        radius_km = params.get('radius_km')

        if center_lat and center_lng and radius_km:
            center_point = Point(float(center_lng), float(center_lat), srid=4326)
            queryset = queryset.filter(
                location__distance_lte=(center_point, D(km=float(radius_km)))
            )

        return queryset


class PropertyDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class PropertyImageUploadAPIView(generics.CreateAPIView):
    queryset = PropertyImage.objects.all()
    serializer_class = PropertyImageUploadSerializer
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]


class MyProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'username': request.user.username,
            'message': 'اگه این رو می‌بینی، یعنی توکنت معتبر بوده!'
        })