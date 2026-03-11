from django.contrib import admin
from .models import Customer, DeliveryPerson, Order, TrackingHistory

admin.site.register(Customer)
admin.site.register(DeliveryPerson)
admin.site.register(Order)
admin.site.register(TrackingHistory)    
