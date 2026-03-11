from django.urls import path
from .views import *

urlpatterns = [
    path('orders/create/', CreateOrderAPIView.as_view()),
    path('customers/create/', CreateCustomerAPIView.as_view(), name='create-customer'),
    path('delivery-persons/create/',CreateDeliveryPersonAPIView.as_view(), name='create-delivery-person'),
    path('orders/track/<uuid:tracking_id>/', TrackOrderAPIView.as_view(), name='track-order'),
    path('orders/update-status/<int:order_id>/', UpdateOrderStatusAPIView.as_view(), name='update-order-status'),
]