from django.urls import path
from .views import PropertyListCreateAPIView,PropertyDetailAPIView, PropertyImageUploadAPIView, MyProfileAPIView

urlpatterns=[
    path('properties/', PropertyListCreateAPIView.as_view(), name='property_list'),
    path('properties/<int:pk>/', PropertyDetailAPIView.as_view(), name='property-detail'),
    path('property-image/', PropertyImageUploadAPIView.as_view(), name='property-image-upload'),
    path('me/', MyProfileAPIView.as_view(), name='my-profile'),
]