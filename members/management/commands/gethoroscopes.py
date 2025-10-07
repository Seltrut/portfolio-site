from members.constants import tone_modifiers, weird_modifiers
from openai import OpenAI
from random import randrange, choice
from members.models import Horoscope, HoroscopeHist
from members.helpers import DataHelper
import os
from django.core.management.base import BaseCommand
import json


class Command(BaseCommand):
    client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
    
    def handle(self, *args, **options):
        self.tries = 0
        self.get_horoscopes()

    def get_horoscopes(self):
        Horoscope.objects.all()
        histories = []
        entries = []
        try:
            for entry in Horoscope.objects.all():
                sign = entry.sign
                horoscope, prompt = self.ask_chatgpt_for_horoscope(sign)
                horoscope = horoscope[horoscope.index('{'):horoscope.index('}')+1]
                print(prompt)
                json_horoscope = json.loads(horoscope)
                print(json_horoscope['horoscope'])
                history = HoroscopeHist(sign=sign, horoscope=json_horoscope['horoscope'], prompt=prompt, vibe=json_horoscope['vibe'])
                histories.append(history)
                entry.horoscope = json_horoscope['horoscope']
                entry.vibe = json_horoscope['vibe']
                entries.append(entry)

            
            DataHelper.save_all(entries)
            DataHelper.save_all(histories)
        except KeyError:
            if self.tries > 5:
                print('Tried 5 times and there was always a problem, please check responses manually')
            else:
                self.tries = self.tries + 1
                print('There was a problem with the json response, trying again...')
                self.get_horoscopes()


    
    def ask_chatgpt_for_horoscope(self, sign: str):
        tone = '' if randrange(10) % 2 == 0 else choice(tone_modifiers)
        weird = choice(weird_modifiers)
        prompt = 'Give me a ' + tone + ' horoscope for ' + sign + ' ' + weird
        response = self.client.responses.create(
            model="gpt-4o",
            instructions="Give me a response that is in valid JSON format and no other words. Include in the JSON the info that was asked of labeled as 'horoscope' in the JSON and a 3 word maximum 'vibe' based on the response given",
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

