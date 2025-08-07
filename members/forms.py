from django import forms
from .models import UploadedImage, Horoscope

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
            })
        }

class LoginForm(forms.ModelForm):
    class Meta:
        fields =['username', 'password',]

class AstroForm(forms.Form):
    select_your_sign = forms.ModelChoiceField(
        queryset=Horoscope.objects.all(), empty_label=None
    )

    class Meta:
        fields = ['select_your_sign']
