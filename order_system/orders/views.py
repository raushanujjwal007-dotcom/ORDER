from rest_framework import viewsets, filters
from .models import Order
from .serializers import OrderSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['GET'])
def dashboard(request):
    total_orders = Order.objects.count()
    total_revenue = sum(order.amount for order in Order.objects.all())
    status_counts = {status: Order.objects.filter(status=status).count() for status, _ in Order.STATUS_CHOICES}

    return Response({
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "orders_per_status": status_counts
    })


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['status', 'customer_name', 'customer_phone']
