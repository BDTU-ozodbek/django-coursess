from django.shortcuts import render, get_object_or_404, redirect
from .models import Course

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})

def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, 'courses/course_detail.html', {'course': course})

def add_to_cart(request, pk):
    course = get_object_or_404(Course, pk=pk)
    cart = request.session.get('cart', [])
    if pk not in cart:
        cart.append(pk)
        request.session['cart'] = cart
    return redirect('course_list')

def cart_view(request):
    cart = request.session.get('cart', [])
    courses = Course.objects.filter(pk__in=cart)
    return render(request, 'courses/cart.html', {'courses': courses})
