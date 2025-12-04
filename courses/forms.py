from django import forms
from .models import LearningRequest, Course
import datetime

class LearningRequestForm(forms.ModelForm):
    desired_start_date = forms.CharField(
        label='Желаемая дата начала обучения',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'ДД.ММ.ГГГГ',
        }),
        help_text='Формат: ДД.ММ.ГГГГ'
    )
    
    class Meta:
        model = LearningRequest
        fields = ['course', 'desired_start_date', 'payment_method']
        widgets = {
            'course': forms.Select(attrs={'class': 'form-select'}),
            'payment_method': forms.RadioSelect(attrs={'class': 'form-check-input'})
        }
        labels = {
            'course': 'Выберите курс',
            'payment_method': 'Способ оплаты'
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['course'].queryset = Course.objects.all()
    
    def clean_desired_start_date(self):
        date_str = self.cleaned_data['desired_start_date'].strip()
        
        normalized = date_str.replace('/', '.').replace('-', '.')
        
        try:
            day, month, year = normalized.split('.')
            return datetime.date(int(year), int(month), int(day))
        except:
            return datetime.date.today()