from . helpers import ColorHelper, BrickDBHelper
from . panel import Panel
from . piece import Piece

import numpy as np
import cv2
import math
import os

class MosaicMakerService():
    '''
    Service for creating a brick mosaic from an image
    '''

    def __init__(self) -> None:
        self.pieces_in_order = []
        self.color_dict = {}
        self.pieces_dict = {}    

    def find_closest_color(self, available_colors, avg_color):
        '''
        Determines the closest available brick color to the given color
        '''
        colors = np.array(available_colors)
        color = np.array(avg_color)

        distances = np.sqrt(np.sum((colors-color)**2,axis=1))
        index_of_smallest = np.where(distances==np.amin(distances))
        smallest_distance = colors[index_of_smallest]
        key = self.color_dict[tuple(smallest_distance[0])]
        if key not in self.pieces_dict:
            self.pieces_dict[key] = 1
        else:
            self.pieces_dict[key] = self.pieces_dict[key] + 1
        self.pieces_in_order.append(key)
        return smallest_distance[0] 

    def hex_to_rgb_list(self, bricks):
        '''
        Converts a list of hex codes to a list of BGR color tuples
        '''
        color_helper = ColorHelper()
        color_dict = {color_helper.hex_to_bgr(brick.hex_cd):brick.lego_id for brick in bricks}
        colors =  list(color_dict.keys())
        return colors, color_dict

    ## saves the directions when the directions was just one image
    @DeprecationWarning
    def save_direction_pieces(self, img, dir_name):
        '''
        **DEPRECATED**
        Saves the directions to a file on the disk
        '''
        print('saving pieces')
        pieces = []
        directory = f'./{dir_name} directions'
        if not os.path.exists(directory):
            os.mkdir(directory)
        os.chdir(directory)
        interval = 200 #This is arbitrary
        for i in range(0, img.shape[0], interval):
            for j in range(0,img.shape[1], interval):
                piece = img[i:i+interval, j:j+interval]
                pieces.append(piece)
                cv2.imwrite(f'{dir_name} {int(i/interval)}x{int(j/interval)}.png', piece)

    def create_mosaic_from_image(self, image):
        '''
        Creates a brick mosaic from a given image 
        '''
        brick_db_helper = BrickDBHelper()
        bricks = brick_db_helper.get_by_piece_id(6141)

        colors, self.color_dict = self.hex_to_rgb_list(bricks)
        img = cv2.imdecode(np.fromstring(image.read(), np.uint8), cv2.IMREAD_COLOR)

        height = img.shape[0]
        width  = img.shape[1]

        interval = 5
        ####new stuff
        x_panel_count = math.ceil(width / 16 / interval)
        y_panel_count = math.ceil(height/ 16 / interval)
        mosaic = [[Panel() for j in range(y_panel_count)] for i in range(x_panel_count)]        

        for y in range(0, int(height/interval)):
            for x in range(0, int(width/interval)):
                pos_x = x * interval
                pos_y = y * interval
                next_x = pos_x + interval
                next_y = pos_y + interval

                pixel = img[pos_y:next_y, pos_x:next_x]

                panel_x = int(x/16)
                panel_y = int(y/16)
                avg_color = np.average(pixel, axis=(0,1))
                piece_color = self.find_closest_color(colors, avg_color)
                piece_id = self.color_dict[tuple(piece_color)]
                piece = Piece(lego_id=piece_id, color=piece_color)

                mosaic[panel_x][panel_y].color_dot(x%16, y%16, piece)        
        ####### END OF NEW STUFF

        # for x in range(len(mosaic)):
        #     for y in range(len(mosaic[0])):
        #         mosaic[y][x].display(x, y)
        # cv2.waitKey(0)
        return self.pieces_dict, mosaic