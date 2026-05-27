from django import forms
from django.contrib.auth import authenticate
from .models import Believer, BelieverPhonenumber

class LoginForm(forms.Form):
    """Custom login form for Believer users"""
    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)

    username = forms.CharField(
        label='Jina la mtumiaji',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control login-input',
            'placeholder': 'Jina la mtumiaji',
            'autocomplete': 'username',
            'required': True,
        })
    )
    password = forms.CharField(
        label='Neno la siri',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control login-input',
            'placeholder': 'Neno la siri',
            'autocomplete': 'current-password',
            'required': True,
        })
    )
    remember_me = forms.BooleanField(
        label='Onesha',
        required=False,
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input',
        })
    )

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if username and password:
            self.user_cache = authenticate(request=self.request, username=username, password=password)
            if self.user_cache is None:
                raise forms.ValidationError(
                    "Jina la mtumiaji au Neno la siri sio sahihi.",
                    code='invalid_login',
                )
            elif not self.user_cache.is_active:
                raise forms.ValidationError(
                    "Akaunti hii haijafungulwa.",
                    code='inactive',
                )
        return self.cleaned_data

    def get_user(self):
        return self.user_cache if hasattr(self, 'user_cache') else None


class RegisterForm(forms.ModelForm):
    """Custom registration form for creating new Believer users"""
    phone_number = forms.CharField(
        label='Namba ya Simu',
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control register-input',
            'placeholder': 'Namba ya Simu (mf. 07xxxxxxxx)',
            'required': True,
        })
    )
    password1 = forms.CharField(
        label='Neno la siri',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control register-input',
            'placeholder': 'Neno la siri',
            'autocomplete': 'new-password',
            'required': True,
        })
    )
    password2 = forms.CharField(
        label='Thibitisha Neno la siri',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control register-input',
            'placeholder': 'Thibitisha Neno la siri',
            'autocomplete': 'new-password',
            'required': True,
        })
    )

    class Meta:
        model = Believer
        fields = ('username', 'first_name', 'last_name', 'gender')
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control register-input',
                'placeholder': 'Jina la mtumiaji',
                'autocomplete': 'username',
                'required': True,
            }),
            'first_name': forms.TextInput(attrs={
                'class': 'form-control register-input',
                'placeholder': 'Jina la Kwanza',
                'required': True,
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control register-input',
                'placeholder': 'Jina la Ukoo',
                'required': True,
            }),
            'gender': forms.Select(attrs={
                'class': 'form-control register-input',
                'required': True,
            }),
        }

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        if BelieverPhonenumber.objects.filter(phone_number=phone_number).exists():
            raise forms.ValidationError(
                "Namba hii ya simu tayari imeshasajiliwa.",
                code='phone_exists',
            )
        return phone_number

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError(
                "Neno la siri halilingani.",
                code='password_mismatch',
            )
        return password2

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if Believer.objects.filter(username=username).exists():
            raise forms.ValidationError(
                "Jina hili limechukuliwa tayari.",
                code='username_exists',
            )
        return username

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        user.is_approved = True
        if commit:
            user.save()
            BelieverPhonenumber.objects.create(
                believer=user,
                phone_number=self.cleaned_data['phone_number']
            )
        return user
