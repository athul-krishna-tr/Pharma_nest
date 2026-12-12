from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import Product
from .models import Category


def home(request):
    categories=Category.objects.all()
    products = Product.objects.all()

    category_id = request.GET.get('category')

    if category_id:
        products=Product.objects.filter(
            category_id=category_id
        )
    return render(
        request,
        'home.html',
        {
        'products' : products,
        'categories' : categories,
        'selected_category' : category_id
        }
        )


def signup(request):
    if request.method =='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confrim_password=request.POST.get(
            'confrim_password'
        )

        if password != confrim_password:

            messages.error(
                request,
                'passwords do not match.'
            )

            return redirect('signup')

        if User.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                'username already exists.'
            )

            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(
            request,
            'Account created successfully.'
        )

        return redirect('login')

    return render(
         request, 
         'signup.html'
    )

    


def user_login(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                'Welcome back!'
            )
            return redirect('home')

        messages.error(
             request,
             'Invalid username or password.'
        )
        
    return render(
        request,
        'login.html'
        )

def user_logout(request):

    logout(request)

    messages.success(
        request,
        'You have been logged out.'
    )
    return redirect('home')


# CREATE + READ
def manage_products(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        Product.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description'),
            category_id=request.POST.get('category'),
            price=request.POST.get('price'),
            stock=request.POST.get('stock'),
            image=request.FILES.get('image')
        )

        messages.success(request, 'Product added successfully!')
        return redirect('manage_products')

    products = Product.objects.all()

    return render(
        request,
        'manage_products.html',
        {
            'products': products,
            'categories': categories
        }
    )


# UPDATE
def update_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    categories = Category.objects.all()

    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.category_id = request.POST.get('category')
        product.price = request.POST.get('price')
        product.stock = request.POST.get('stock')

        if request.FILES.get('image'):
            product.image = request.FILES.get('image')

        product.save()

        messages.success(request, 'Product updated successfully!')
        return redirect('manage_products')

    return render(
        request,
        'manage_products.html',
        {
            'products': Product.objects.all(),
            'categories': categories,
            'product': product
        }
    )


# DELETE
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')

    return redirect('manage_products')


# ADD TO CART
def add_to_cart(request, product_id):

    if request.method == 'POST':

        product = get_object_or_404(
            Product,
            id=product_id
        )

        cart = request.session.get('cart', {})

        product_id = str(product.id)

        if product_id in cart:
            cart[product_id] += 1
        else:
            cart[product_id] = 1

        request.session['cart'] = cart

        messages.success(
            request,
            'Product added to cart successfully!'
        )

    return redirect('home')

def view_cart(request):
    cart = request.session.get('cart', {})

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(
            Product,
            id=product_id
        )

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(
        request,
        'cart.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )


def update_cart(request, product_id):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        product_id = str(product_id)

        action = request.POST.get('action')

        if product_id in cart:
            if action == 'increase':
                product = get_object_or_404(Product, id=product_id)

                if cart[product_id] < product.stock:
                    cart[product_id] += 1
                    messages.success(request, 'Quantity increased!')

                else:
                    messages.warning(request, 'Stock limit reached!')

            elif action == 'decrease':
                if cart[product_id] > 1:
                    cart[product_id] -= 1
                else:
                    del cart[product_id]

            request.session['cart'] = cart

    return redirect('view_cart')


def remove_from_cart(request, product_id):
    if request.method == 'POST':
        cart = request.session.get('cart', {})
        product_id = str(product_id)

        if product_id in cart:
            del cart[product_id]
            request.session['cart'] = cart
            messages.success(request, 'Product removed from cart!')

    return redirect('view_cart')
