from django import forms
from .models import Profile
from django.forms import ModelForm
from allauth.account.forms import LoginForm,SignupForm


class ProfileForm(ModelForm):
    class Meta:
        model=Profile
        exclude=['user']
        widgets={
            'displayname':forms.TextInput(attrs={'placeholder':'Display Name','class': 'form-input'}),
            'info':forms.Textarea(attrs={'class': 'form-input min-h-32','placeholder':'Add information about yourself','rows':4}),
            'image':forms.FileInput(attrs={'accept':'image/*','class':  '''
                                                                                    block w-full text-sm text-slate-300
                                                                                    file:mr-4
                                                                                    file:rounded-lg
                                                                                    file:border-0
                                                                                    file:bg-gray-200
                                                                                    file:px-4
                                                                                    file:py-2
                                                                                    hover:file:bg-gray-300
                                                                                '''}),
        }

class CustomLoginForm(LoginForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["login"].widget.attrs.update({
            "class": "form-input",
            "placeholder": "Username or Email"
        })

        self.fields["password"].widget.attrs.update({
            "class": "form-input",
            "placeholder": "Password"
        })

class CustomSignupForm(SignupForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({
            "class": "form-input",
            "placeholder": "Username"
        })

        self.fields["email"].widget.attrs.update({
            "class": "form-input",
            "placeholder": "Email Address"
        })

        self.fields["password1"].widget.attrs.update({
            "class": "form-input",
            "placeholder": "Password"
        })

        self.fields["password2"].widget.attrs.update({
            "class": "form-input",
            "placeholder": "Confirm Password"
        })