from rest_framework_gis.serializers import GeoFeatureModelSerializer
from .models import Property, PropertyImage
from rest_framework import serializers

class PropertySerializer(GeoFeatureModelSerializer):
    class Meta:
        model=Property
        geo_field='location'
        fields=['id',
                'title',
                'property_type',
                'listing_type',
                'price',
                'area',
                'address',
                ]
class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model=PropertyImage
        fields=['id', 'image', 'uploaded_at']

class PropertyDetailSerializer(GeoFeatureModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    class Meta:
        model=Property
        geo_field='location'
        fields=[
            'id',
            'title',
            'property_type',
            'listing_type',
            'description',
            'price',
            'area',
            'address',
            'images',
            'created_at',
        ]

class PropertyImageUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = '__all__'



