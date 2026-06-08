from django import forms
from .models import Profile
from django.forms import ModelForm

class ProfileForm(ModelForm):
    class Meta:
        model=Profile
        fields=['displayname','image','info']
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
