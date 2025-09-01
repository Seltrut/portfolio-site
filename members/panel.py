import numpy as np
import cv2
from . piece import Piece
from . helpers import ColorHelper

## One lego panel for building a mosaic
## In general will  consist of 16 x 16 pieces
class Panel:
    '''
    One brick panel for building a mosaic.
    In general will consist of 16 x 16 pieces
    '''
    
    def __init__(self) -> None:
        self.__side_len = 16
        side_pixels = self.__side_len * 50
        self.image = np.zeros((side_pixels, side_pixels, 3), np.uint8)
        self.pieces = self.create_blank_panel()
        self.unique_pieces = {}
    
    def __str__(self) -> str:
        result = ''
        for i in range(self.__side_len):
            for j in range(self.__side_len):
                result += f'{self.pieces[i][j]} / '
            result += '\n'
        return result
    
    ## Creates a panel filled with white pieces
    def create_blank_panel(self) -> list[list[Piece]]:
        '''
        Initialize the panel with all white (blank) Pieces
        '''
        pieces = []
        for i in range(self.__side_len):
            row = []
            for j in range(self.__side_len):
                piece = Piece(lego_id=(i, j), hex_cd='FFFFFF')
                row.append(piece)
                self.image = self.add_dot(i, j, self.image, piece.color)
            pieces.append(row)
        return pieces

    def add(self, x:int, y:int, piece:Piece) -> None:
        '''
        Replace the piece at the given (x,y) position on the panel
        with a new one of the designated color
        '''
        if self.pieces[x][y].get_lego_id() == 0:
            self.pieces[x][y] = piece
            self.image = self.add_dot(x, y, self.image, piece.color)

    def add_dot(self, x:int, y:int, img:np.ndarray, color) -> np.ndarray:
        '''
        Creates a single dot representation of a piece of the given color at coordinates (x,y)
        '''
        radius = 25
        diameter = 2 * radius
        color = (int(color[0]), int(color[1]), int(color[2]))
        center_coord = (x * diameter + radius, y * diameter + radius)
        img = cv2.circle(img, center_coord, radius, color, -1)
        return img
    
    ## replace the piece at location (x,y) with the given piece
    def color_dot(self, x:int, y:int, piece:Piece) -> None:
        '''
        Replace the piece at location (x,y) with the given piece
        '''
        radius = 25
        diameter = 2 * radius
        color = piece.color
        color = (int(color[0]), int(color[1]), int(color[2]))
        center_coord = (x * diameter + radius, y * diameter + radius)
        self.image = cv2.circle(self.image, center_coord, radius, color, -1)
        self.pieces[x][y].set_color(color)

    def get_unique_pieces(self) -> dict:
        '''
        Returns the set of unique pieces.
        if the set is empty the set is generated from the current piece
        on the panel.
        '''
        if not self.unique_pieces:
            for row in self.pieces:
                print('row')
                for col in row:
                    print('col')
                    key = col.get_hex_cd()
                    if key in self.unique_pieces:
                        print(f'adding {key}')
                        self.unique_pieces[key] = self.unique_pieces[key] + 1
                    else:
                        print(f'new {key}')
                        self.unique_pieces[key] = 1
        return self.unique_pieces
    
    def display(self, x, y) -> None:
        '''
        Displays the panel in it's own window
        '''
        cv2.imshow(f'panel {x} {y}', self.image)
        cv2.waitKey(0)

    @DeprecationWarning
    def save(self, img_name: str, x: int, y: int) -> None:
        '''
        DEPRECATED
        Save the panel itself to an image on the local disk
        '''
        directory = '/media/mosaics/'
        cv2.imwrite(f'{directory}{img_name}{x}x{y}.jpg')

## Tests displaying a panel
def test_create_panel_image(p:Panel) -> None:
    
    cv2.imshow('test',p.image)
    cv2.waitKey(0)

def get_image(self):
    return self.image
    
if __name__ == "__main__":
    p = Panel()
    d = Piece(23, 'BBAA77', ColorHelper.hex_to_bgr('BBAA77'))
    p.color_dot(3, 4, d)
    print(p.pieces[3][4])
    print(p.pieces[4][4])
    print(p.get_unique_pieces())
    p.show_unique_pieces()
    test_create_panel_image(p)




