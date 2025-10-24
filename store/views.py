from django.shortcuts import render, get_object_or_404, redirect, HttpResponse
from .models import Category, Product
from .forms import CheckoutForm
from django.template.loader import render_to_string
import uuid

def home(request):
    categories = Category.objects.all()
    featured = Product.objects.filter(featured=True)[:6]
    products = Product.objects.all()[:12]
    return render(request, 'store/home.html', {'categories': categories, 'featured': featured, 'products': products})

def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.all()
    return render(request, 'store/category.html', {'category': category, 'products': products})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'store/product_detail.html', {'product': product})

# Simple session cart
def add_to_cart(request, slug):
    cart = request.session.get('cart', {})
    cart[slug] = cart.get(slug, 0) + 1
    request.session['cart'] = cart
    return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for slug, qty in cart.items():
        try:
            p = Product.objects.get(slug=slug)
            subtotal = float(p.price) * qty
            items.append({'product': p, 'qty': qty, 'subtotal': subtotal})
            total += subtotal
        except Product.DoesNotExist:
            pass
    return render(request, 'store/cart.html', {'items': items, 'total': total})

def remove_from_cart(request, slug):
    cart = request.session.get('cart', {})
    if slug in cart:
        del cart[slug]
        request.session['cart'] = cart
    return redirect('cart_detail')

def checkout(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('home')
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Simulate order creation
            order_id = str(uuid.uuid4()).split('-')[0].upper()
            # In real app, save order & integrate payment gateway here.
            # We'll show a simulated Razorpay checkout page with order_id and amount.
            total = 0
            for slug, qty in cart.items():
                try:
                    p = Product.objects.get(slug=slug)
                    total += float(p.price) * qty
                except Product.DoesNotExist:
                    pass
            request.session['last_order'] = {'id': order_id, 'name': form.cleaned_data['name'], 'total': total}
            return render(request, 'store/payment_simulated.html', {'order_id': order_id, 'total': total})
    else:
        form = CheckoutForm()
    return render(request, 'store/checkout.html', {'form': form})

def invoice_download(request):
    # Create a simple HTML invoice using last_order in session
    order = request.session.get('last_order')
    if not order:
        return redirect('home')
    html = render_to_string('store/invoice.html', {'order': order})
    response = HttpResponse(html, content_type='text/html')
    response['Content-Disposition'] = f'attachment; filename="invoice_{order["id"]}.html"'
    return response
