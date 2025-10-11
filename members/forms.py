from django import forms
from .models import UploadedImage, Horoscope, Contact

class UploadImageForm(forms.ModelForm):
    image = forms.ImageField(label='')
    class Meta: 
        model = UploadedImage
        fields = ['image',]
        widgets = {
            'image': forms.FileInput(attrs={
                'on_change': 'handleFiles(this.files)',
                'type': 'file',
                'id': 'fileElem',
                'accept': 'image/*',
                'class': 'bg-seltrut-light file:size-32'
            })
        }

class LoginForm(forms.ModelForm):
    class Meta:
        fields =['username', 'password',]

class AstroForm(forms.Form):
    select_your_sign = forms.ModelChoiceField(
        queryset=Horoscope.objects.all(),
        empty_label=None, 
        widget=forms.Select(
                attrs={
                    'class': 'w-screen xl:w-80 h-fit text-8xl xl:text-4xl text-yellow-400 bg-blue-600 text-center ring-2 ring-yellow-600 font-semibold',
                    'onchange': 'displaySign();',
                    'onload': 'displaySign();'
                }
            )
    )

    class Meta:
        fields = ['select_your_sign']

    class Media:
        js = [
            {
                'defer': True
            }
        ]

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'organization', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'border-b-2 border-seltrut-dark p-1',
                'placeholder': 'The Space Pope'
            }),
            'email': forms.TextInput(attrs={
                'class': 'border-b-2 border-seltrut-dark p-1',
                'placeholder': 'spacepope1@gmail.com'
            }),
            'organization': forms.TextInput(attrs={
                'class': 'border-b-2 border-seltrut-dark p-1',
                'placeholder': 'The Space Vatican'
            }),
            'message': forms.Textarea(attrs={
                'class': 'resize-none border-b-2 border-seltrut-dark w-full p-2',
                'placeholder': 'Hey, cool projects, let\'s be friends'
            }),

        }
