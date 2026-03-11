from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
import uuid
from .serializers import *



class CreateOrderAPIView(APIView):

    def post(self,request):
        customer_id = request.data.get("customer_id")
        delivery_person_id = request.data.get("delivery_person_id")
        product_name = request.data.get("product_name")
        quantity = request.data.get("quantity")
        total_price = request.data.get("total_price")
        delivery_address = request.data.get("delivery_address")
        current_location = request.data.get("current_location")
        expected_delivery_date = request.data.get("expected_delivery_date")
        status_value = request.data.get("status")

        try:
            customer = Customer.objects.get(customer_id=customer_id)
        except Customer.DoesNotExist:
            return Response({
                "status": "fail",
                "message": "Customer not found"
            },status=status.HTTP_404_NOT_FOUND)

        delivery_person = None
        if delivery_person_id:
            delivery_person = DeliveryPerson.objects.filter(delivery_person_id=delivery_person_id).first()


        
        order_id = "ORD-" + str(uuid.uuid4().hex[:8]).upper()

        tracking_id = "TRK-" + str(uuid.uuid4().hex[:8]).upper()

        order = Order.objects.create(
            order_id=order_id,
            tracking_id=tracking_id,
            customer=customer,
            delivery_person=delivery_person,
            product_name=product_name,
            quantity=quantity,
            total_price=total_price,
            delivery_address=delivery_address,
            current_location=current_location,
            expected_delivery_date=expected_delivery_date,
            status=status_value
        )

        TrackingHistory.objects.create(
            order=order,
            status=order.status,
            location=current_location,
            remarks="Order Created"
        )

        return Response({
            "status": "success",
            "message": "Order created successfully",
            "order_id": order.order_id,
            "tracking_id": order.tracking_id
        }, status=status.HTTP_201_CREATED)


class TrackOrderAPIView(APIView):
  def track_order(request):
    tracking_id = request.data.get("tracking_id")

    if not tracking_id:
        return Response({
            "status": "fail",
            "message": "tracking_id is required"
        }, status=status.HTTP_400_BAD_REQUEST)

    order = Order.objects.filter(tracking_id=tracking_id).first()

    if not order:
        return Response({
            "status": "fail",
            "message": "Order not found"
        }, status=status.HTTP_404_NOT_FOUND)

    history_data = []
    for history in order.tracking_history.all().order_by("created_at"):
        history_data.append({
            "status": history.status,
            "location": history.location,
            "remarks": history.remarks,
            "created_at": history.created_at
        })

    return Response({
        "status": "success",
        "message": "Order tracking fetched successfully",
        "data": {
            "order_id": order.order_id,
            "tracking_id": order.tracking_id,
            "customer_name": order.customer.name,
            "product_name": order.product_name,
            "quantity": order.quantity,
            "total_price": str(order.total_price),
            "delivery_address": order.delivery_address,
            "current_location": order.current_location,
            "status": order.status,
            "tracking_history": history_data
        }
    },status=status.HTTP_200_OK)
        
class UpdateOrderStatusAPIView(APIView):
    def put(self,request):
        order_id = request.data.get("order_id")
        new_status = request.data.get("status")
        new_location = request.data.get("current_location")
        remarks = request.data.get("remarks", "")
        try:
            order = Order.objects.get(id=order_id)

            new_status = request.data.get("status")
            new_location = request.data.get("current_location")
            remarks = request.data.get("remarks", "")

            if new_status:
                order.status = new_status
            if new_location:
                order.current_location = new_location

            order.save()

            TrackingHistory.objects.create(
                order=order,
                status=order.status,
                location=order.current_location,
                remarks=remarks
            )

            return Response({
                "status": "success",
                "message": "Order status updated successfully",
                "data": OrderSerializer(order).data
            }, status=status.HTTP_200_OK)

        except Order.DoesNotExist:
            return Response({
                "status": "fail",
                "message": "Order not found"
            }, status=status.HTTP_404_NOT_FOUND)
            
class CreateCustomerAPIView(APIView):
   def create_customer(request):
    try:
        name = request.data.get("name")
        phone = request.data.get("phone")
        email = request.data.get("email")
        address = request.data.get("address")

       
        if not name or not phone:
            return Response({
                "status": "fail",
                "message": "name and phone are required"
            }, status=status.HTTP_400_BAD_REQUEST)

       
        customer = Customer.objects.create(
            name=name,
            phone=phone,
            email=email,
            address=address
        )

        return Response({
            "status": "success",
            "message": "Customer created successfully",
            "data": {
                "customer_id": customer.customer_id,
                "name": customer.name,
                "phone": customer.phone,
                "email": customer.email,
                "address": customer.address,
                "created_at": customer.created_at
            }
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({
            "status": "error",
            "message": str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CreateDeliveryPersonAPIView(APIView):
  def create_delivery_person(request):
    try:
        name = request.data.get("name")
        phone = request.data.get("phone")
        vehicle_number = request.data.get("vehicle_number")

        #  validation
        if not name or not phone:
            return Response({
                "status": "fail",
                "message": "name and phone are required"
            }, status=status.HTTP_400_BAD_REQUEST)

        delivery_person = DeliveryPerson.objects.create(
            name=name,
            phone=phone,
            vehicle_number=vehicle_number
        )

        return Response({
            "status": "success",
            "message": "Delivery person created successfully",
            "data": {
                "delivery_person_id": delivery_person.delivery_person_id,
                "name": delivery_person.name,
                "phone": delivery_person.phone,
                "vehicle_number": delivery_person.vehicle_number,
                "created_at": delivery_person.created_at
            }
        },status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response({
            "status": "error",
            "message": str(e)
        },status=status.HTTP_500_INTERNAL_SERVER_ERROR)

