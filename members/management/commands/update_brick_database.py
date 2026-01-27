from members.constants import tone_modifiers, weird_modifiers
import rebrick
from openai import OpenAI
from random import randrange, choice
from members.models import Horoscope, HoroscopeHist
from members.helpers import DataHelper
import os
from django.core.management.base import BaseCommand
import json


class Command(BaseCommand):
          
    
    def handle(self, *args, **options):
        self.API_KEY = os.environ.get('REBRICK_API_KEY')
        rebrick.init(self.API_KEY)
        self.update_brick_database()

    def update_brick_database(self):
        '''
        update database to include only currently available bricks according to rebrick
        '''
        piece_id = 6141

        ## get set info
        response = rebrick.lego.get_part_colors(piece_id)
        result = json.loads(response.read())
        print(result)

        # current_results = []
        # count = 0
        # found_count = 0
        # for res in result['results']:
        #     count += 1
        #     print(count)
        #     res_response = json.loads(rebrick.lego.get_part_color(part_id=piece_id, color_id=res['color_id']).read())
        #     if res_response['year_to'] >= 2023:
        #         found_count += 1 
        #         current_results.append(res)
        
        # print(current_results)
        # print(found_count)

        # # #print instance of results
        # print(result['results'][0])

        # # # # #create helper
        # lego_db_helper = LegoDBHelper()

        # for piece in current_results:
        #     lego_db_helper.add_row(piece, piece_id)

        # lego_db_helper.commit_to_db()
        pass

    # def get_horoscopes(self):
    #     Horoscope.objects.all()
    #     histories = []
    #     entries = []
    #     try:
    #         for entry in Horoscope.objects.all():
    #             sign = entry.sign
    #             horoscope, prompt = self.ask_chatgpt_for_horoscope(sign)
    #             horoscope = horoscope[horoscope.index('{'):horoscope.index('}')+1]
    #             print(prompt)
    #             json_horoscope = json.loads(horoscope)
    #             print(json_horoscope['horoscope'])
    #             history = HoroscopeHist(sign=sign, horoscope=json_horoscope['horoscope'], prompt=prompt, vibe=json_horoscope['vibe'])
    #             histories.append(history)
    #             entry.horoscope = json_horoscope['horoscope']
    #             entry.vibe = json_horoscope['vibe']
    #             entries.append(entry)

            
    #         DataHelper.save_all(entries)
    #         DataHelper.save_all(histories)
    #     except KeyError:
    #         if self.tries > 5:
    #             print('Tried 5 times and there was always a problem, please check responses manually')
    #         else:
    #             self.tries = self.tries + 1
    #             print('There was a problem with the json response, trying again...')
    #             self.get_horoscopes()


    
    # def ask_chatgpt_for_horoscope(self, sign: str):
    #     tone = '' if randrange(10) % 2 == 0 else choice(tone_modifiers)
    #     weird = choice(weird_modifiers)
    #     prompt = 'Give me a ' + tone + ' horoscope for ' + sign + ' ' + weird
    #     response = self.client.responses.create(
    #         model="gpt-4o",
    #         instructions="Give me a response that is in valid JSON format and no other words. Include in the JSON the info that was asked of labeled as 'horoscope' in the JSON and a 3 word maximum 'vibe' based on the response given",
    #         input=prompt,
    #     )
    #     return response.output_text, prompt