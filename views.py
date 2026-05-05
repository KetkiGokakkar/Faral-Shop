from django.shortcuts import render, get_object_or_404
from .models import Product, Order ,OrderItem
from .forms import OrderForm


def home(request):
    products = Product.objects.filter(available=True)
    return render(request, 'store/home.html', {'products': products})


def place_order(request):
    products = Product.objects.filter(available=True)

    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            order = form.save()

            for product in products:
                quantity = int(request.POST.get(f'quantity_{product.id}', 0))

                if quantity > 0:
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=quantity
                    )

            if order.items.count() == 0:
                order.delete()
                form.add_error(None, 'Please select at least one product.')
            else:
                return render(request, 'store/order_success.html', {'order': order})
    else:
        form = OrderForm()

    return render(request, 'store/place_order.html', {
        'form': form,
        'products': products,
    })

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'store/order_detail.html', {'order': order})