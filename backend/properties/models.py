#from django.db import models
from django.contrib.gis.db import models #since we are going to store the polygon of points not the number of points
# Create your models here.
class Property(models.Model):
    PROPERTY_TYPE_CHOICE=[
        ('residential','مسکونی'),
        ('commercial','تجاری'),
        ('industrial','صنعتی'),
        ('land','زمین')
    ]
    LISTING_STATUS_CHOICE=[
        ('for_sale','برای فروش'),
        ('for_rent','برای رهن'),
        ('sold','فروش رفته'),
        ('rented','اجاره شده')
    ]
    title=models.CharField(max_length=200)
    description=models.TextField(blank=True)

    property_type=models.CharField(max_length=20, choices=PROPERTY_TYPE_CHOICE)
    listing_type=models.CharField(max_length=20, choices=LISTING_STATUS_CHOICE, default='for_sale')

    price=models.DecimalField(max_digits=15, decimal_places=0)
    area=models.DecimalField(max_digits=10, decimal_places=2)

    address=models.CharField(max_length=300, blank=True)
    location=models.PointField(srid=4326)

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    class Meta: #means when ever we want a list of property it shows the list of property ordered by the time of creation
        ordering=['-created_at']

    def __str__(self): #means when showing a property insted of showing something like" propert 1" it shows the title of peoprty in DB
        return self.title
class PropertyImage(models.Model):
    property= models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images',)
    image=models.ImageField(upload_to='properties/')
    uploaded_at=models.DateTimeField(auto_now_add=True)

