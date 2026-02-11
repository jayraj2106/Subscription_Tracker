from django.shortcuts import render , redirect
from django.contrib.auth.models import User , auth
from django.contrib.auth import authenticate , login , logout
from home.models import Contact , Subscription
from django.contrib import messages

def home(request):
    if request.user.is_anonymous:
        return redirect('loginuser')
    
    subscriptions = Subscription.objects.filter(user=request.user)

    monthly_total = 0 
    yearly_total = 0

    for sub in subscriptions:
        if sub.billing_cycle == 'monthly':
            monthly_total += sub.price
            yearly_total += sub.price * 12
        elif sub.billing_cycle == 'yearly':
            yearly_total += sub.price
            monthly_total += sub.price / 12

    context = {
        'subscriptions': subscriptions,
        'monthly_total': monthly_total,
        'yearly_total': yearly_total
    }
    
    return render(request, 'index.html', context)

def loginuser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
        
    return render(request, 'login.html')

def logoutuser(request):
    logout(request)
    return redirect('loginuser')
    

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        contact = Contact(name = name, email = email, subject = subject, message = message)
        contact.save()
        messages.success(request, 'Your message has been sent!')
        return redirect('contact')
    
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        return redirect('loginuser')
    return render(request, 'register.html')


def add_subscription(request):
    if request.user.is_anonymous:
        return redirect('loginuser')
    
    if request.method == 'POST':
        app_name = request.POST.get('app_name')
        price = request.POST.get('price')
        billing_cycle = request.POST.get('billing_cycle')
        end_date = request.POST.get('end_date')
        email = request.POST.get('email')

        subscription = Subscription(
            user=request.user,
            app_name=app_name,
            price=price,
            billing_cycle=billing_cycle,
            end_date=end_date,
            email=email
        )
        subscription.save()
        return redirect('home')
    return render(request, 'index.html')


def delete_subscription(request, subscription_id):
    if request.user.is_anonymous:
        return redirect('loginuser')
    
    subscription = Subscription.objects.get(id=subscription_id, user=request.user)
    subscription.delete()
    return redirect('home')