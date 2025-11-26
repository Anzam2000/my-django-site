from django import forms
from .models import Guest


class GuestForm(forms.ModelForm):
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

    # Явно определяем поля
    attendance = forms.ChoiceField(
        choices=ATTENDANCE_CHOICES,
        widget=forms.RadioSelect(),
        label='Сможете ли присутствовать на нашем торжестве?',
        required=True
    )

    guest_count = forms.ChoiceField(
        choices=GUEST_COUNT_CHOICES,
        widget=forms.RadioSelect(),
        label='Количество гостей (включая вас)',
        required=True
    )

    drink_choices = forms.MultipleChoiceField(
        choices=DRINK_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label='Что предпочитаете из напитков?'
    )

    class Meta:
        model = Guest
        fields = ['name', 'email', 'guest_count', 'attendance', 'drink_choices', 'other_drink', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите ваше имя и фамилию'
            }),
            'email': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Да/нет'
            }),
            'other_drink': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Укажите ваш вариант напитка'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Ваши пожелания для нас...',
                'rows': 4
            }),
        }
        labels = {
            'name': 'Ваше имя и фамилия',
            'email': 'Нужен ли вам трансфер до места проведения торжества?',
            'other_drink': 'Если выбрали "Другое", укажите ваш напиток',
            'message': 'Пожелания молодоженам',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Убираем пустые варианты
        self.fields['attendance'].empty_label = None
        self.fields['guest_count'].empty_label = None

    def clean(self):
        cleaned_data = super().clean()
        drink_choices = cleaned_data.get('drink_choices', [])
        other_drink = cleaned_data.get('other_drink', '')
        attendance = cleaned_data.get('attendance')
        guest_count = cleaned_data.get('guest_count')

        # Если выбран вариант "Другое", но поле пустое
        if 'other' in drink_choices and not other_drink:
            self.add_error('other_drink', 'Пожалуйста, укажите ваш вариант напитка')

        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        # Сохраняем выбранные напитки как строку в поле drinks модели
        drinks_list = self.cleaned_data.get('drink_choices', [])
        instance.drinks = ', '.join(drinks_list)

        if commit:
            instance.save()
        return instance

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Убираем пустой вариант
        self.fields['attendance'].empty_label = None

    def clean(self):
        cleaned_data = super().clean()
        drink_choices = cleaned_data.get('drink_choices', [])
        other_drink = cleaned_data.get('other_drink', '')

        # Если выбран вариант "Другое", но поле пустое
        if 'other' in drink_choices and not other_drink:
            self.add_error('other_drink', 'Пожалуйста, укажите ваш вариант напитка')

        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        # Сохраняем выбранные напитки как строку в поле drinks модели
        drinks_list = self.cleaned_data.get('drink_choices', [])
        instance.drinks = ', '.join(drinks_list)

        if commit:
            instance.save()
        return instance