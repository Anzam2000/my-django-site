from django.shortcuts import render, redirect
from django.contrib import messages
from .models import DressCodeImage
from .forms import GuestForm


def index(request):
    # Дата свадьбы
    wedding_date = '2026-06-20 15:00:00'

    # Тайминг мероприятия
    timeline = [
        {'time': '15:00', 'title': 'Сбор гостей', 'description': 'Встреча гостей, знакомство, welcome-напитки'},
        {'time': '15:30', 'title': 'Welcome-фуршет', 'description': 'Легкие закуски и общение перед церемонией'},
        {'time': '16:00', 'title': 'Выездная церемония',
         'description': 'Торжественное бракосочетание под открытым небом'},
        {'time': '16:30', 'title': 'Банкет', 'description': 'Праздничный ужин, тосты и поздравления'},
        {'time': '23:00', 'title': 'Окончание праздника', 'description': 'Торт и прощание с гостей'},
    ]

    # Изображения дресс-кода
    dress_code_images = DressCodeImage.objects.all()

    # Форма для гостей
    form = GuestForm()

    if request.method == 'POST':
        form = GuestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Спасибо за ваш ответ! Мы очень ждем вас на нашей свадьбе!')
            return redirect('success')

    context = {
        'wedding_date': wedding_date,
        'timeline': timeline,
        'dress_code_images': dress_code_images,
        'form': form,
    }

    return render(request, 'saitapp/index.html', context)


def success(request):
    return render(request, 'saitapp/success.html')