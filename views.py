from django.shortcuts import render, redirect
from .models import FoodItem, Order


# 🔐 LOGIN VIEW (SESSION BASED – MULTI USER)
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        users = {
            'admin': 'admin',
            'mayuri': 'sanudb2004',
            'sanu': '123',
            'pratham': '2209'
        }

        if username in users and users[username] == password:
            request.session['user'] = username
            return redirect('home')
        else:
            return render(request, 'bookings/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'bookings/login.html')


# 🏠 HOME PAGE
def home(request):
    if not request.session.get('user'):
        return redirect('login')

    items = FoodItem.objects.all()
    return render(request, 'bookings/home.html', {'items': items})


# ➕ ADD TO CART
def add_to_cart(request, item_id):
    if not request.session.get('user'):
        return redirect('login')

    cart = request.session.get('cart', [])
    if item_id not in cart:
        cart.append(item_id)

    request.session['cart'] = cart
    return redirect('home')


# 🛒 CART PAGE
def cart(request):
    if not request.session.get('user'):
        return redirect('login')

    cart = request.session.get('cart', [])
    items = FoodItem.objects.filter(id__in=cart)
    total = sum(item.price for item in items)

    return render(request, 'bookings/cart.html', {
        'items': items,
        'total': total
    })


# 🧾 BILL PAGE
def bill(request):
    if not request.session.get('user'):
        return redirect('login')

    cart = request.session.get('cart', [])
    items = FoodItem.objects.filter(id__in=cart)

    total = 0
    names = []
    for item in items:
        total += item.price
        names.append(item.name)

    order = Order.objects.create(
        items=", ".join(names),
        total_amount=total
    )

    request.session['cart'] = []

    return render(request, 'bookings/bill.html', {
        'items': items,
        'total': total,
        'order': order
    })


# 📦 ALL ORDERS
def orders(request):
    if not request.session.get('user'):
        return redirect('login')

    all_orders = Order.objects.all().order_by('-created_at')
    return render(request, 'bookings/orders.html', {'orders': all_orders})


# 📃 FOOD LIST
def food_list(request):
    if not request.session.get('user'):
        return redirect('login')

    foods = FoodItem.objects.all()
    return render(request, 'bookings/food_list.html', {'foods': foods})


# 🚪 LOGOUT
def logout_view(request):
    request.session.flush()
    return redirect('login')
