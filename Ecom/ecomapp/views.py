from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Ecommerce,Cart,CartItem
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
# Create your views here.
def index(request):
    prod_list = Ecommerce.objects.all()
    context={
        'prod_list':prod_list,
    }
    return render(request,'ecomapp/index.html', context)


def product_detail(request, id):
    product = get_object_or_404(Ecommerce, id=id)

    return render(request, "ecomapp/product_detail.html", {
        "product": product
    })


@login_required(login_url='users:login')
def add_to_cart(request, id):
    product = get_object_or_404(Ecommerce, id=id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart')


@login_required(login_url='users:login')
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)

    items = CartItem.objects.filter(cart=cart)

    total = sum(item.total_price() for item in items)

    return render(request, 'ecomapp/cart.html', {
        'items': items,
        'total': total
    })


@login_required(login_url='users:login')
def remove_item(request, id):
    item = CartItem.objects.get(id=id)
    item.delete()
    return redirect('cart')


@login_required(login_url='users:login')
def dashboard(request):
    """Show user's products"""
    user_products = Ecommerce.objects.filter(owner=request.user)
    context = {
        'products': user_products,
    }
    return render(request, 'ecomapp/dashboard.html', context)


@login_required(login_url='users:login')
def create_product(request):
    """Create a new product"""
    if request.method == 'POST':
        prod_name = request.POST.get('prod_name')
        prod_desc = request.POST.get('prod_desc')
        prod_rate = request.POST.get('prod_rate')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        
        product = Ecommerce.objects.create(
            prod_name=prod_name,
            prod_desc=prod_desc,
            prod_rate=prod_rate,
            price=price,
            image=image,
            owner=request.user
        )
        return redirect('dashboard')
    
    return render(request, 'ecomapp/create_product.html')


@login_required(login_url='users:login')
def edit_product(request, id):
    """Edit a product (only owner can edit)"""
    product = get_object_or_404(Ecommerce, id=id)
    
    # Check if user is the owner
    if product.owner != request.user:
        return redirect('index')
    
    if request.method == 'POST':
        product.prod_name = request.POST.get('prod_name', product.prod_name)
        product.prod_desc = request.POST.get('prod_desc', product.prod_desc)
        product.prod_rate = request.POST.get('prod_rate', product.prod_rate)
        product.price = request.POST.get('price', product.price)
        
        if request.FILES.get('image'):
            product.image = request.FILES.get('image')
        
        product.save()
        return redirect('dashboard')
    
    context = {'product': product}
    return render(request, 'ecomapp/edit_product.html', context)


@login_required(login_url='users:login')
def delete_product(request, id):
    """Delete a product (only owner can delete)"""
    product = get_object_or_404(Ecommerce, id=id)
    
    # Check if user is the owner
    if product.owner != request.user:
        return redirect('index')
    
    if request.method == 'POST':
        product.delete()
        return redirect('dashboard')
    
    context = {'product': product}
    return render(request, 'ecomapp/delete_product.html', context)