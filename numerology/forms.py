"""
Forms for the numerology application.
"""
from django import forms


class NumerologyForm(forms.Form):
    """Form for numerology calculation."""
    
    MODE_CHOICES = [
        ('single', 'Одна дата рождения'),
        ('double', 'Две даты рождения (для пары)'),
    ]
    
    INPUT_MODE_CHOICES = [
        ('city', 'Один город'),
        ('file', 'Файл с городами'),
    ]
    
    mode = forms.ChoiceField(
        choices=MODE_CHOICES,
        initial='single',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        label='Режим'
    )
    
    birth_date1 = forms.CharField(
        max_length=20,
        label='Дата рождения 1',
        help_text='Формат: YYYY-MM-DD, DD.MM.YYYY или DD/MM/YYYY',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '1990-01-15'
        })
    )
    
    birth_date2 = forms.CharField(
        max_length=20,
        required=False,
        label='Дата рождения 2',
        help_text='Формат: YYYY-MM-DD, DD.MM.YYYY или DD/MM/YYYY',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '1990-01-15'
        })
    )
    
    input_mode = forms.ChoiceField(
        choices=INPUT_MODE_CHOICES,
        initial='city',
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        label='Ввод городов'
    )
    
    city_name = forms.CharField(
        max_length=200,
        required=False,
        label='Название города',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Москва'
        })
    )
    
    city_file = forms.FileField(
        required=False,
        label='Файл с городами',
        help_text='Текстовый файл с названиями городов (по одному на строку). Если не выбран, будет использован файл russia.txt по умолчанию.',
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': '.txt'
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        mode = cleaned_data.get('mode')
        input_mode = cleaned_data.get('input_mode')
        
        # Validate birth_date2 if mode is double
        if mode == 'double':
            birth_date2 = cleaned_data.get('birth_date2')
            if not birth_date2:
                raise forms.ValidationError({
                    'birth_date2': 'Пожалуйста, введите вторую дату рождения'
                })
        
        # Validate city input based on input_mode
        if input_mode == 'city':
            city_name = cleaned_data.get('city_name')
            if not city_name:
                raise forms.ValidationError({
                    'city_name': 'Пожалуйста, введите название города'
                })
        else:  # input_mode == 'file'
            # File is optional - if not provided, will use default russia.txt
            pass
        
        return cleaned_data
