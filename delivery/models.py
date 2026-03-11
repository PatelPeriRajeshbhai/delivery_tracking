from django.db import models


class OrderStatus(models.TextChoices):
    PENDING = 'PENDING','Pending'
    CONFIRMED = 'CONFIRMED','Confirmed'
    PACKED = 'PACKED','Packed'
    SHIPPED = 'SHIPPED','Shipped'
    IN_TRANSIT = 'IN_TRANSIT','In Transit'
    OUT_FOR_DELIVERY = 'OUT_FOR_DELIVERY','Out for Delivery'
    DELIVERED = 'DELIVERED','Delivered'
    CANCELLED = 'CANCELLED','Cancelled'
    RETURNED = 'RETURNED','Returned'


class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class DeliveryPerson(models.Model):
    delivery_person_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    vehicle_number = models.CharField(max_length=30, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    or_id = models.AutoField(primary_key=True)
    order_id = models.CharField(max_length=50, unique=True)
    tracking_id = models.CharField(max_length=50, unique=True)
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE,related_name='orders')
    delivery_person = models.ForeignKey(DeliveryPerson,on_delete=models.SET_NULL,null=True,blank=True,related_name='orders')
    product_name = models.CharField(max_length=150)
    quantity = models.PositiveIntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    delivery_address = models.TextField()
    current_location = models.CharField(max_length=255, blank=True, null=True)
    expected_delivery_date = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=30,choices=OrderStatus.choices,default=OrderStatus.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product_name} - {self.status}"


class TrackingHistory(models.Model):
    th_id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='tracking_history')
    status = models.CharField(max_length=50)
    location = models.CharField(max_length=255, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order.order_id} - {self.status}"

