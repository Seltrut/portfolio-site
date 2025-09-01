from django import forms
from .constants import EASY, NORMAL, HARD, EXTREME, EASY_DECKS, NORMAL_DECKS, HARD_DECKS, EXTREME_DECKS, DIFFICULTY

DIFFICULTY_CHOICES = (
    (EASY_DECKS, EASY),
    (NORMAL_DECKS, NORMAL),
    (HARD_DECKS, HARD),
    (EXTREME_DECKS, EXTREME)
)
class DifficultyForm(forms.Form):
    difficulty_level = forms.ChoiceField(choices=DIFFICULTY_CHOICES, widget=forms.RadioSelect(attrs={'class': 'bg-slate-200 grid grid-cols-4 m-1 h-fill'}))

    class Meta:
        fields = [DIFFICULTY]
