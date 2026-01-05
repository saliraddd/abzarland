from cart.models import Cart


def cart_processor(request):
    """
    Context processor برای نمایش تعداد آیتم‌های سبد خرید در تمام صفحات
    """
    cart_items_count = 0
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            cart_items_count = cart.items.count()
        except Cart.DoesNotExist:
            cart_items_count = 0
    
    return {
        'cart_items_count': cart_items_count,
    }
