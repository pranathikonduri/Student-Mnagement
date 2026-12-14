import re

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Student

User = get_user_model()


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].widget.attrs.update({'class': 'form-control'})
        self.fields['username'].widget.attrs.update({'class': 'form-control', 'autocomplete': 'username'})
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'autocomplete': 'new-password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'autocomplete': 'new-password'})

    def clean_email(self):
        email = self.cleaned_data['email'].strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'autocomplete': 'username'})
    )
    password = forms.CharField(
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'autocomplete': 'current-password'}),
    )


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ('name', 'roll_number', 'email', 'department', 'year', 'phone_number')
        labels = {'name': 'Student name'}
        help_texts = {
            'phone_number': 'Enter a 10-digit Indian mobile number. You may include the +91 country code.',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'roll_number': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'phone_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'type': 'tel',
                    'autocomplete': 'tel',
                    'inputmode': 'tel',
                }
            ),
        }

    def clean_phone_number(self):
        phone_number = re.sub(r'[\s()-]', '', self.cleaned_data['phone_number'])
        if phone_number.startswith('+91'):
            phone_number = phone_number[3:]
        elif len(phone_number) == 12 and phone_number.startswith('91'):
            phone_number = phone_number[2:]

        if not re.fullmatch(r'[6-9]\d{9}', phone_number):
            raise forms.ValidationError(
                'Enter a valid 10-digit Indian mobile number starting with 6, 7, 8, or 9.'
            )
        return phone_number

    def clean_roll_number(self):
        return self.cleaned_data['roll_number'].strip()

    def clean_name(self):
        return self.cleaned_data['name'].strip()

    def clean_department(self):
        return self.cleaned_data['department'].strip()
