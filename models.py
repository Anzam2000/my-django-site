from django.db import models


class Guest(models.Model):
    ATTENDANCE_CHOICES = [
        ('yes', 'Я буду/ мы будем'),
        ('maybe', 'Отвечу позже'),
        ('no', 'Прийти не получится'),
    ]

    GUEST_COUNT_CHOICES = [
        (1, '1 человек'),
        (2, '2 человека'),
        (3, '3 человека'),
        (4, '4 человека'),
        (5, '5 и более человек'),
    ]

    DRINK_CHOICES = [
        ('vodka', 'Водка'),
        ('tinctures', 'Авторские настойки'),
        ('cognac', 'Коньяк'),
        ('whiskey', 'Виски'),
        ('champagne', 'Шампанское'),
        ('white_wine', 'Белое вино'),
        ('red_wine', 'Красное вино'),
        ('non_alcoholic', 'Не пью алкогольные напитки'),
        ('other', 'Другое'),
    ]

    name = models.CharField(max_length=200, verbose_name='Имя и фамилия')
    email = models.TextField(verbose_name='Электронная почта')
    guest_count = models.IntegerField(
        choices=GUEST_COUNT_CHOICES,
        verbose_name='Количество гостей',
        default=1
    )
    attendance = models.CharField(
        max_length=10,
        choices=ATTENDANCE_CHOICES,
        verbose_name='Присутствие на торжестве'
    )
    drinks = models.TextField(
        verbose_name='Предпочтения в напитках',
        blank=True
    )
    other_drink = models.CharField(
        max_length=200,
        verbose_name='Другой напиток',
        blank=True
    )
    message = models.TextField(
        verbose_name='Пожелания',
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата ответа')

    class Meta:
        verbose_name = 'Гость'
        verbose_name_plural = 'Гости'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class DressCodeImage(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    image = models.ImageField(upload_to='dress_code/', verbose_name='Изображение')
    description = models.TextField(verbose_name='Описание')
    order = models.IntegerField(default=0, verbose_name='Порядок')

    class Meta:
        verbose_name = 'Изображение дресс-кода'
        verbose_name_plural = 'Изображения дресс-кода'
        ordering = ['order']

    def __str__(self):
        return self.title