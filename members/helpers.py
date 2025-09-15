import rebrick
import json
from . models import LegoBrick
from PIL import Image
from io import BytesIO
import base64

class ColorHelper():

    def __init__(self):
        '''
        WE BE INIT AINT WE
        '''
        pass
    
    def hex_to_bgr(self, hex_cd):
        '''
        Convert hex to BGR color
        '''
        if len(hex_cd) != 6:
            raise ValueError('hex_cd should have a length of 6')
        rgb =  tuple(int(hex_cd[i:i+2], 16) for i in (0, 2, 4))
        bgr =  self.rgb_to_bgr(rgb)
        return bgr
    
    def rgb_to_bgr(self, color):
        '''
        Convert RGB color to BGR color
        '''
        red = color[0]
        green = color[1]
        blue = color[2]
        return (blue, green, red)
    
    def bgr_to_hex(self, color):
        '''
        Convert BGR color to hex
        '''
        blue = color[0]
        green = color[1]
        red = color[2]
        return '{:02x}{:02x}{:02x}'.format(red, green, blue)
    
class BrickDBHelper():
    '''
    Helper for interacting with the rebrick api and the bricks in the database
    '''
   
    def __init__(self) -> None:

      self.API_KEY = "9ae6321fbe86b420e884560f124ce1bd"
      # init rebrick module for general reading
      rebrick.init(self.API_KEY)

    def retrieve_color_info(self, color_id: int):
      '''
      Retrieve data about a given color from the rebrick API
      '''
      response = rebrick.lego.get_color(color_id)
      return json.loads(response.read())

    def get_by_piece_id(self, piece_id: int):
       '''
       Returns all pieces in the database with the
       given piece id
       '''
       return LegoBrick.objects.all().filter(piece_id=piece_id)
    
    ## Returns all the hex codes that a piece with the given id is available in
    def get_hex_cds_by_id(self, piece_id: int):
       '''
       Returns all the hex codes that a piece with the
       given id is available in
       '''
       return LegoBrick.objects.all().filter(piece_id=piece_id).values_list('hex_cd', flat=True).distinct()
        
ASTRO_CHOICES = (
    ('ARIES', 'Aries'),
    ('TAURUS' , 'Taurus'),
    ('GEMINI' , 'Gemini'),
    ('CANCER' , 'Cancer'),
    ('LEO' , 'Leo'),
    ('VIRGO' , 'Virgo'),
    ('LIBRA' , 'Libra'),
    ('SCORPIO' , 'Scorpio'),
    ('SAGGITTARIUS' , 'Saggittarius'),
    ('CAPRICORN' , 'Capricorn'),
    ('AQUARIUS' , 'Aquarius'),
    ('PISCES' , 'Pisces')
)
class AstroHelper():

    def find_zodiac_sign(self, day: int, month: int): 
        '''
        Checks moth and date within the valid range of 
        a specified zodiac
        '''
        if month > 12 or month < 1:
            raise ValueError('The month value should be between 1 and 12 (January - December)')
        elif day > 31 or day < 1:
            raise ValueError('The day value should be between 1 and 31 (sometimes as low as 29)')
        
        if month == 3: 
            astro_sign = 'Pisces' if (day < 21) else 'Aries'
            
        elif month == 4: 
            astro_sign = 'Aries' if (day < 20) else 'Taurus'
            
        elif month == 5: 
            astro_sign = 'Taurus' if (day < 21) else 'Gemini'
            
        elif month == 6: 
            astro_sign = 'Gemini' if (day < 21) else 'Cancer'
            
        elif month == 7: 
            astro_sign = 'Cancer' if (day < 23) else 'Leo'
            
        elif month == 8: 
            astro_sign = 'Leo' if (day < 23) else 'Virgo'
            
        elif month == 9: 
            astro_sign = 'Virgo' if (day < 23) else 'Libra'
            
        elif month == 10: 
            astro_sign = 'Libra' if (day < 23) else 'Scorpio'
            
        elif month == 11: 
            astro_sign = 'Scorpio' if (day < 22) else 'Saggittarius'

        elif month == 12: 
            astro_sign = 'Saggittarius' if (day < 22) else 'Capricorn'
            
        elif month == 1: 
            astro_sign = 'Capricorn' if (day < 20) else 'Aquarius'
            
        elif month == 2: 
            astro_sign = 'Aquarius' if (day < 19) else 'Pisces'
            
        return astro_sign
    
## Helper for allowing opencv images to be displayed in the browser without saving them to the database/disk
class ImageDisplayHelper():
    '''
    Helper for allowing opencv images to be displayed
    in the browser without saving them to the 
    database/disk
    '''

    def numpy_to_image(self, numpy_image):
        '''
        Create a PIL image from a numpy array
        '''
        image = Image.fromarray(numpy_image, 'RGB')
        return image
    
    def image_to_uri(self, pil_image:Image):
        '''
        Create a uri from a PIL image
        '''
        data = BytesIO()
        pil_image.save(data, 'JPEG')
        data64 = base64.b64encode(data.getvalue())
        return u'data:img/jpeg;base64,'+data64.decode('utf-8') 
    
    def numpy_to_uri(self, numpy_image):
        '''
        Create a uri from a numpy array
        '''
        image = self.numpy_to_image(numpy_image)
        return self.image_to_uri(image)
    
class DataHelper():
    '''
    Helper for all things related to database models
    '''

    def save_all(new_entries):
        '''
        Save an entire list of new model entries
        '''
        for entry in new_entries:
            entry.save()
