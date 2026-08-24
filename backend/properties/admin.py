from django.contrib.gis.admin import GISModelAdmin
from django.contrib import admin
from .models import Property, PropertyImage

class PropertyImageInline(admin.TabularInline):
    model=PropertyImage
    extra=1

@admin.register(Property)
class PropertyAdmin(GISModelAdmin):
    list_display=["title", "property_type","listing_type","price","area"]
    list_filter=["property_type","listing_type"]
    search_fields=["title","address"]
    inline=[PropertyImageInline]


# Register your models here.
