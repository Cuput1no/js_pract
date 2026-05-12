from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import RegisteredUser, Transport

class RegistrationForm(UserCreationForm):
    
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = RegisteredUser
        fields = ("username", "email", "phone_number")

# Додаємо поле Email
class LoginForm(AuthenticationForm):
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={'placeholder': 'example@mail.com'})
    )

    
    field_order = ['username', 'email', 'password']

   
    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        
        user = self.get_user() 

        if user and user.email != email:
            raise forms.ValidationError("Email не збігається з логіном!")
        
        return cleaned_data
    

class TransportForm(forms.ModelForm):
    class Meta:
        model = Transport
        fields = ['title', 'vehicle_type', 'price_per_hour', 'battery_capacity', 'image','map_url']

        labels = {
            'title': 'Назва моделі',
            'vehicle_type': 'Вид транспорту',
            'price_per_hour': 'Ціна за годину (грн)',
            'battery_capacity': 'Місткість акумулятора (mAh)',
            'image': 'Завантажити фото',
            'map_url': 'Посилання на мапу'
        }
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Наприклад: Xiaomi M365'}),
            'price_per_hour': forms.NumberInput(attrs={'step': '0.01'}),
            'battery_capacity': forms.NumberInput(attrs={'placeholder': '15000'}),
            'map_url': forms.URLInput(attrs={'placeholder': 'https://maps.app.goo.gl/...'})
        }