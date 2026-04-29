from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Order

class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'

    def get_queryset(self):
        user = self.request.user
        
        # РОЛЕВАЯ МОДЕЛЬ (Требование задания):
        # 1. Admin (is_superuser) и Manager (is_staff) видят ВСЕ заказы
        if user.is_superuser or user.is_staff:
            return Order.objects.all().order_by('-created_at')
        
        # 2. Client (обычный юзер) видит только СВОИ заказы
        return Order.objects.filter(user=user).order_by('-created_at')
