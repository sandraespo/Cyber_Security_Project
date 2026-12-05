from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        label='Username',
        help_text='(Choose a username for your account.)',
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput,
        help_text=(
            '(Use at least 8 characters. Do not use a common password, '
            'only numbers, or a password too similar to your username.)'
        ),
    )
    password2 = forms.CharField(
        label='Confirm password',
        widget=forms.PasswordInput,
        help_text='(Enter the same password again.)',
    )

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')
