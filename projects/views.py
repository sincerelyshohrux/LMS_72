from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Ro\'yxatdan muvaffaqiyatli o\'tdingiz! Iltimos, tizimga kiring.')
            return redirect('login')
        else:
            messages.error(request, 'Xatolik yuz berdi. Iltimos, qayta urinib ko\'ring.')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})