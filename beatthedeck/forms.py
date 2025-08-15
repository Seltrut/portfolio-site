from django import forms

DIFFICULTY_CHOICES = (
    (12, 'Easy'),
    (9,'Normal'),
    (6, 'Hard'),
    (4, 'Extreme')
)
class DifficultyForm(forms.Form):
    difficulty_level = forms.ChoiceField(choices=DIFFICULTY_CHOICES, widget=forms.RadioSelect(attrs={'class': 'bg-slate-200 grid grid-cols-4 m-1 h-fill'}))

    class Meta:
        fields = ['difficulty_level']
