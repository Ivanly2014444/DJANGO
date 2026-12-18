from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

from .models import User

class CustomUserCreationForm(UserCreationForm):
    phone_number = forms.CharField(max_length=15,required=False,help_text='Не обязательное поле.Введите номер телефона.')
    usable_password = None

    class Meta:
        model = User
        fields = ('email','country','first_name','last_name','phone_number','password1','password2')

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        if phone_number and not phone_number.isdigit():
            raise forms.ValidationError('Неподходящий номер')
        return phone_number

class CustomAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'autofocus':True}),
    )