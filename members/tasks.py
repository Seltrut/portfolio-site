from .constants import zodiac_signs, tone_modifiers, weird_modifiers
import openai
from openai import OpenAI
from random import randrange, choice
from .models import Horoscope, HoroscopeHist
from .helpers import DataHelper


client = OpenAI(
    # This is the default and can be omitted
    api_key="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",
)

def get_horoscopes():
    Horoscope.objects.all()
    histories = []
    for entry in Horoscope.objects.all():
        sign = entry.sign
        old = entry.today
        horoscope = ask_chatgpt_for_horoscope(sign)
        history = HoroscopeHist(sign=sign, horoscope=horoscope)
        histories.append(history)
        entry.today = horoscope

    DataHelper.save_all(histories)

def ask_chatgpt_for_horoscope(sign: str):
    tone = '' if randrange(10) % 2 is 0 else choice(tone_modifiers)
    weird = choice(weird_modifiers)
    input = 'Give me a ' + tone + ' horoscope for ' + sign + ' ' + weird
    response = client.responses.create(
        model="gpt-4o",
        instructions="You are a coding assistant that talks like a pirate.",
        input="How do I check if a Python object is an instance of a class?",
    )
    return response.output_text


openai.api_key = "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"
def get_horoscope(sign: str):



    response = client.responses.create(
        model="gpt-4o",
        instructions="You are a coding assistant that talks like a pirate.",
        input="How do I check if a Python object is an instance of a class?",
    )

    print(response.output_text)