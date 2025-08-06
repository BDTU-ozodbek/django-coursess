from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, get_user_model
from .forms import CustomUserRegisterForm, CustomLoginForm
from django.contrib import messages

CustomUser = get_user_model()

def register_view(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Bu email bilan foydalanuvchi allaqachon mavjud.")
            return render(request, 'accounts/register.html')

        user = CustomUser.objects.create_user(
            email=email,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            password=password
        )
        user.save()
        messages.success(request, "Ro'yxatdan o'tdingiz. Iltimos, tizimga kiring.")
        return redirect('login')  # bu 'login' URL nomi bo'lishi kerak

    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Xush kelibsiz!")
            return redirect('course_list')
        else:
            messages.error(request, "Email yoki parol noto‘g‘ri!")
    else:
        form = CustomLoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "Chiqdingiz!")
    return redirect('login')
