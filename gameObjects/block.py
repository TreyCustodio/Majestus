from . import Drawable, Animated, FireIcon
from utils import vec, RESOLUTION, COORD, rectAdd, SpriteManager
import pygame

from os import path

"""
Blocks are static, 16x16, cube-shaped objects
that impede the player's movement.
"""
class Block(Drawable):
    def __init__(self, position=vec(0,0), offset = (5,0), vanish = False,
                 id = 0):
        super().__init__(position, "Objects.png", offset)
        self.id = id
        self._update = False
        self._lock = False
        self.ignore_collision = False
        self.width = 16
        self.height = 16
        self.popProjectiles = True
        self.vanish = vanish
        self.block = True
    
    def getSize(self):
        return vec(self.width, self.height)
    
    def draw(self, drawSurface, drawBox = False):
        super().draw(drawSurface, drawBox)
        
    def update(self, player):
        if player.pushing == True:
            player.pushing = False

class IBlock(Block):
    """
    Invisible blocks
    """
    def __init__(self, position = vec(0,0), width = 16, height = 16,
                 popProjectiles = True, vanish = False):
        super().__init__(position, (0,0), vanish)
        self.popProjectiles = popProjectiles
        self.width = width
        self.height = height

    def getCollisionRect(self):
        return pygame.Rect(self.position, (self.width, self.height))
    
    def draw(self, drawSurface, drawBox = False):
        super().draw(drawSurface, drawBox)
    

# class Tile(object):
#     return

class GrottoTile(Animated):
    """
    Uses the grotto tileset
    """
    TILES = {
        "red_top_1":            (0,0),
        "red_bottom_1":         (0,1),

        "red_top_2":            (1,0),
        "red_bottom_2":         (1,1),

        "green_top_2":          (2,0),
        "green_bottom_2":       (2,1),

        "green_top_1":          (3,0),
        "green_bottom_1":       (3,1),

        "green_corner":         (4,0),
        "red_corner":           (5,0),

        "red_corner_water":     (6,0),
        "green_corner_water":   (7,0),

        "outer_tile":           (8,0),

        # = Water Tiles = #
        "water_tl":             (11,0),
        "water_tm":             (12,0),
        "water_tr":             (13,0),
        "water_ml":             (11,1),
        "water_mm":             (12,1),
        "water_mr":             (13,1),
        "water_bl":             (11,2),
        "water_bm":             (12,2),
        "water_br":             (13,2)
    }


    def __init__(self, position,
                 add_collision = True,
                 tile = "", orientation = "",
                 row_offset = 0):
        self.tileset = path.join("levels", "_tilesets", "grotto.png")

        if tile == "":
            offset = (0,0)
        else:
            if "water" in tile:
                self.id="water"
            offset = GrottoTile.TILES[tile]

        self.orientation = orientation
        self.row_offset = row_offset

        super().__init__(position, fileName = self.tileset, offset=offset)
        self.offset = offset

    def set_image(self):
        offset = (self.offset[0], self.offset[1] + self.row_offset)

        # Need to change these values for animation in the future #
        self.image = SpriteManager.getInstance().getSprite(self.fileName, offset)

        if self.orientation == "":
            pass
        elif self.orientation == "left":
            self.image = pygame.transform.rotate(self.image, 90)
        elif self.orientation == "up":
            self.image = pygame.transform.rotate(self.image, 180)
        elif self.orientation == "right":
            self.image = pygame.transform.rotate(self.image, 270)
            
        
    def update(self, seconds, motion=False):
        self.animationTimer += seconds
        
        if self.animationTimer > 1 / self.framesPerSecond:
            
            if motion:
                if self.motionTick == 0:
                    self.motionTick = 1
                elif self.motionTick == 1:
                    self.motionTick = 2
                elif self.motionTick == 2:
                    self.motionTick = 3
                elif self.motionTick == 3:
                    self.motionTick = 0

            self.frame += 1
            self.frame %= self.nFrames
            
            self.animationTimer -= 1 / self.framesPerSecond
            self.set_image()

class Terrain(IBlock):
    def __init__(self, position=vec(0, 0), width=16, height=16, popProjectiles=True, vanish=False, id = ""):
        super().__init__(position, width, height, popProjectiles, vanish)
        self.id = id

class Lava(Terrain):
    def __init__(self, position=vec(0, 0), width=16, height=16, popProjectiles=True, vanish=False):
        super().__init__(position, width, height, popProjectiles, vanish, "lava")

    def draw(self, drawSurface, drawBox = False):
        super().draw(drawSurface, False)
        self.speedFactor = 1.5 #value to decrease speed by
        if drawBox:
            collision = rectAdd(-Drawable.CAMERA_OFFSET, self.getCollisionRect())
            pygame.draw.rect(drawSurface, (255,100,0), collision, 1)



class Trigger(IBlock):
    """
    Triggers activate when the player collides with them
    """
    def __init__(self, position = vec(0,0), text="", door = -1, width = 16, height = 16,
                 id = 0):

        if door == 0:
            super().__init__((16*9, (16*13)))
        elif door == 3:
            super().__init__((0 - 16, 6*16))
        elif door == 2:
            super().__init__((16*9, (-16)))
        elif door == 1:
            super().__init__((RESOLUTION[0], 6*16))
        
        #Specific pos
        elif door == 5:
            super().__init__(position, (1,0))

        elif door == 6:
            super().__init__((RESOLUTION[0] * 2, 6*16))

        ##Quadrant 2
        elif door == 10:
            super().__init__((16*9 +304, (16*12 + 8)))

        elif door == 13:
            super().__init__((0 +304, 6*16))
            
        elif door == 12:
            super().__init__((16*9 +304, (-6)))

        elif door == 11:
            super().__init__((RESOLUTION[0]-16 +304, 6*16))
        
        ##Quadrant 3
        elif door == 20:
            super().__init__((16*9 + 608, (16*12 + 8)))
        elif door == 23:
            super().__init__((0 + 608, 6*16))
            
        elif door == 22:
            super().__init__((16*9 + 608, (-6)))

        elif door == 21:
            super().__init__((RESOLUTION[0]-16 + 608, 6*16))

        else:
            super().__init__(position)
            self.width = width
            self.height = height

        self.id = id
        self.door = door
        self.text = text
    
    def draw(self, drawSurface, drawBox):
        super().draw(drawSurface, drawBox)

    def getCollisionRect(self):
        if self.door == 0 or self.door == 2 or self.door == 10 or self.door == 12 or self.door == 20 or self.door == 22:
            return pygame.Rect((self.position[0]-8, self.position[1]), (32, 16))
        elif self.door == 1 or self.door == 3:
            return pygame.Rect((self.position[0],self.position[1]-8), (16,32))
        else:
            return pygame.Rect(self.position, (self.width, self.height))
    
    def interact(self, player, engine):
        engine.displayText(self.text)
        player.vel = vec(0,0)

class Torch(Animated):
    def __init__(self, position = vec(0,0), color = 0, lit = True):
        if lit:
            super().__init__(position, "torch.png", (0,color))
        else:
            super().__init__(position, "torch.png", (0,4))
            color = 4
        self.lit = lit
        self.nFrames = 4
        self.framesPerSecond = 8

        self.row = color
        if color == 1 or color == 3:
            self.frame = 2
        
        self.interactable = False
        self.interactIcon = FireIcon((self.position[0],self.position[1]-16))
    
    def getInteractionRect(self):
        return pygame.Rect((self.position[0]-8, self.position[1]-8), (32,32))
    
    def setInteractable(self):
        self.interactable = True
    
    def light(self):
        if not self.lit:
            self.row = 0
            self.lit = True
    
    def draw(self, drawSurface):
        super().draw(drawSurface)
        if self.interactable:
            self.interactIcon.draw(drawSurface)
    
    def update(self, seconds):
        
        super().update(seconds)
        
        if self.interactable:
            self.interactIcon.update(seconds)