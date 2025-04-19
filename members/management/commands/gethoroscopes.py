from members.constants import tone_modifiers, weird_modifiers
from openai import OpenAI
from random import randrange, choice
from members.models import Horoscope, HoroscopeHist
from members.helpers import DataHelper
import os
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    # client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
    client = OpenAI(api_key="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")
    
    def handle(self, *args, **options):
        self.get_horoscopes()
        # return super().handle(*args, **options)

    def get_horoscopes(self):
        Horoscope.objects.all()
        histories = []
        for entry in Horoscope.objects.all():
            sign = entry.sign
            horoscope, prompt = self.ask_chatgpt_for_horoscope(sign)
            history = HoroscopeHist(sign=sign, horoscope=horoscope, prompt=prompt)
            histories.append(history)
            entry.today = horoscope
            entry.save()
        DataHelper.save_all(histories)
    
    def ask_chatgpt_for_horoscope(self, sign: str):
        tone = '' if randrange(10) % 2 == 0 else choice(tone_modifiers)
        weird = choice(weird_modifiers)
        prompt = 'Give me a ' + tone + ' horoscope for ' + sign + ' ' + weird
        response = self.client.responses.create(
            model="gpt-4o",
            input=prompt,
        )
        return response.output_text, prompt




# client = OpenAI(
#     api_key=os.environ.get('OPENAI_API_KEY'),
# )

# def get_horoscopes():
#     Horoscope.objects.all()
#     histories = []
#     for entry in Horoscope.objects.all():
#         sign = entry.sign
#         horoscope = ask_chatgpt_for_horoscope(sign)
#         history = HoroscopeHist(sign=sign, horoscope=horoscope)
#         histories.append(history)
#         entry.today = horoscope

#     DataHelper.save_all(histories)

# def ask_chatgpt_for_horoscope(sign: str):
#     tone = '' if randrange(10) % 2 == 0 else choice(tone_modifiers)
#     weird = choice(weird_modifiers)
#     prompt = 'Give me a ' + tone + ' horoscope for ' + sign + ' ' + weird
#     response = client.responses.create(
#         model="gpt-4o",
#         input=prompt,
#     )
#     return response.output_text

