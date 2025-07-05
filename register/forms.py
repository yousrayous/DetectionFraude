from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

class RegisterForm(UserCreationForm):
    email = forms.EmailField(label='Adresse e-mail')
    first_name = forms.CharField(max_length=30, label='Prénom')
    last_name = forms.CharField(max_length=30, label='Nom de famille')
    date_of_birth = forms.DateField(label='Date de naissance', help_text='YYYY-MM-DD')
    phone_number = forms.CharField(max_length=15, label='Numéro de téléphone')

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "date_of_birth", "email", "phone_number", "password1", "password2"]

    def clean_phone_number(self):
        phone_number = self.cleaned_data['phone_number']
        # Vérifiez si le numéro de téléphone est valide selon vos critères
        if len(phone_number) < 10:
            raise ValidationError("Le numéro de téléphone doit comporter au moins 10 caractères.")
        return phone_number
