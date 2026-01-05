from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from cart.models import Cart


@login_required
def order_list(request):
    """نمایش لیست سفارش‌های کاربر"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail(request, pk):
    """نمایش جزئیات یک سفارش"""
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})


@login_required
def create_order(request):
    """ایجاد سفارش جدید از سبد خرید"""
    cart = get_object_or_404(Cart, user=request.user)
    
    if not cart.items.exists():
        messages.error(request, 'سبد خرید شما خالی است.')
        return redirect('cart:cart_detail')
    
    # ایجاد سفارش جدید
    order = Order.objects.create(
        user=request.user,
        total_price=cart.total_price,
        status='pending'
    )
    
    # کپی کردن آیتم‌های سبد خرید به سفارش
    for item in cart.items.all():
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price  # ذخیره قیمت فعلی محصول
        )
    
    # خالی کردن سبد خرید
    cart.items.all().delete()
    
    messages.success(request, f'سفارش شما با موفقیت ثبت شد. شماره سفارش: {order.id}')
    return redirect('orders:order_detail', pk=order.id)
