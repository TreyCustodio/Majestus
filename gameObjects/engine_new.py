from pygame import Surface, Rect, transform

from gameObjects import GrottoTile
from gameObjects import *

from .player import *
from utils import vec, RESOLUTION, INV, get_door_position, get_exit_position

from abc import ABC, abstractmethod
import os
import re
import math

EM = EventManager.getInstance()

"""
Helper Classes
"""
class LevelElement:
    """An abstract element of the level"""
    def __init__(self, position = vec(0,0), size = RESOLUTION, room_dir = ""):
        self.position = position
        self.image = Surface(size, pygame.SRCALPHA)
        self.room_dir = room_dir
    
    def draw(self, surf):
        surf.blit(self.image, self.position - Drawable.CAMERA_OFFSET)

    def set_image(self):
        return
    
    def update(self, seconds):
        if not self.animate:
            return
        
        self.animation_timer += seconds

        if self.animation_timer > 1 / self.fps:
            self.frame += 1
            self.frame %= self.nFrames

            self.animation_timer -= 1 / self.fps
            self.set_image()

class Floor(LevelElement):
    """A drawable Floor"""
    def __init__(self, position = vec(0,0), size = RESOLUTION, room_dir = "", fps = 3, animate = False, nFrames = 0):
        super().__init__(position, size, room_dir)
        
        files = os.listdir(os.path.join("images", "levels", room_dir))
        pattern = re.compile(r'^tiles_(\d+).png$')
        matches = [f for f in files if pattern.match(f)]
        count = len(matches)

        if count > 1:
            self.animate = True
            self.fps = fps
            self.nFrames = count
            self.frame = 0
            self.animation_timer = 0.0
            self.image = SpriteManager.getInstance().getFx(room_dir, "tiles_0.png")

        else:
            self.animate = False
            self.image = SpriteManager.getInstance().getFx(room_dir, "tiles.png")

    def set_image(self):
        self.image = SpriteManager.getInstance().getFx(self.room_dir, "tiles_" + str(self.frame) + ".png")
    
    
    
class Ground(LevelElement):
    """A drawable Ground which lies above the Floor"""
    def __init__(self, position = vec(0,0), size = RESOLUTION, room_dir = "", fps = 3, animate = False, nFrames = 0):
        super().__init__(position, size, room_dir)
        
        files = os.listdir(os.path.join("images", "levels", room_dir))
        pattern = re.compile(r'^ground_(\d+).png$')
        matches = [f for f in files if pattern.match(f)]
        count = len(matches)

        if count > 1:
            self.animate = True
            self.fps = fps
            self.nFrames = count
            self.frame = 0
            self.animation_timer = 0.0
            self.image = SpriteManager.getInstance().getFx(room_dir, "ground_0.png")

        else:
            self.animate = False
            self.image = SpriteManager.getInstance().getFx(room_dir, "ground.png")

    def set_image(self):
        self.image = SpriteManager.getInstance().getFx(self.room_dir, "ground_" + str(self.frame) + ".png")


class Walls(LevelElement):
    """A drawable Wall Image"""
    def __init__(self, position = vec(0,0), size = RESOLUTION, room_dir = "", fps = 3):
        super().__init__(position, size, room_dir)
        
        files = os.listdir(os.path.join("images", "levels", room_dir))
        pattern = re.compile(r'^walls_(\d+).png$')
        matches = [f for f in files if pattern.match(f)]
        count = len(matches)


        if count > 1:
            self.animate = True
            self.fps = fps
            self.nFrames = count
            self.frame = 0
            self.animation_timer = 0.0
            self.image = SpriteManager.getInstance().getFx(room_dir, "walls_0.png")

        else:
            self.animate = False
            self.image = SpriteManager.getInstance().getFx(room_dir, "walls.png")

    def set_image(self):
        self.image = SpriteManager.getInstance().getFx(self.room_dir, "walls_" + str(self.frame) + ".png")
    



"""
Engine Class
"""
class MajestusEngine(ABC):
    """An Abstract engine that controls the game's objects"""
    def __init__(self, size = RESOLUTION, enemies = [], max_enemies = 0, npcs = [], bgm = "01", room_dir = "",
                 roomId = -1, has_ground = False,
                 has_reward = False, reward = None,
                 room_name = "",
                 shop_items = []):

        #   == Metadata ==    #
        self.room_dir = room_dir
        self.size = size
        if room_name != "":
            self.room_name = Drawable(vec(0,48), path.join("levels", room_dir, room_name))
        else:
            self.room_name = None

        self.floor = Floor(room_dir=room_dir)
        if has_ground:
            self.ground = Ground(room_dir=room_dir)
        else:
            self.ground = None
        self.walls = Walls(room_dir=room_dir)
        self.roomId = -1
        self.bgm = bgm
        self.boss_theme = None
        self.camera = Camera.getInstance()
        self.camera_blend = -5
        self.has_reward = has_reward
        self.reward = reward
        self.reward_spawned = False


        # === Camera === #
        self.camera_lock_y = None
        self.camera_lock_x = None
        self.camera_lock_active = False
        self.camera_lock_transition = False
        



        #   == General States ==  #
        self.dead = False
        self.quitting = False
        self.fighting_boss = False
        self.draw_boss_health = False
        self.initialized = False

        # == Shopping Data == #
        self.shopping = False
        self.shop_keeper = None
        self.highlighter = None
        self.shop_hud = None
        self.selected_item = None

        #   == Dialogue States and Objects == #
        self.speaking = False
        self.text_box = None
        self.icon = None
        self.cube_state = None
        self.box_pos = vec(0,0)
        self.cutscene = False
        self.prompt_result = False
        self.text = ""
        self.char_sound = "text_2.wav"

        #   == Transition States ==   #
        self.readyToTransition = False
        self.lock_transition = False
        self.transporting = False
        self.transporting_area = False
        self.tra_room = None
        self.tra_pos = None
        self.tra_keepBGM = False
        self.enemyCounter = 0

        #   == Fading Data == #
        self.fading = False
        self.whiting = False
        
        #   == Standalone Objects and Managers == #
        self.player = None
        self.boss = None
        self.bossHealthbar = None
        self.hud = HudManager.getInstance()

        #   == Object Lists == #
        ##  Interactable Entities   ##
        self.npcs = npcs
        self.shop_items = shop_items

        ##  Enemies to Load ##
        self.enemies = enemies

        ##  Currently Loaded Enemies    ##
        self.loaded_enemies = []

        ##  Player's Weapons    ##
        self.weapons = []
        
        ##  Drops to Pickup ##
        self.drops = []

        ##  Collision Blocks ##
        self.blocks = []
        self.triggers = []
        self.switches = []

        ## Map Elements ##
        self._tiles = []

        ##  Doors   ##
        self.doors = []

        ##  Additional Layers to Draw   ##
        self.layer_1 = []
        self.layer_2 = []
        self.layer_3 = []
        self.layer_4 = []
        self.layer_5 = []

        #   == Counters / Trackers ==   #
        self.drop_count = 0

        return

    """
    === Abstract Methods ===
    """
    @abstractmethod
    def load_blocks(self):
        return

    @abstractmethod
    def load_doors(self):
        return
    
    @abstractmethod
    def trigger_collision(self, trigger_id):
        """Handle trigger collision based on the trigger's id"""
        return

    @abstractmethod
    def load_progress(self):
        """Load any additional data that is subject to change based on 
        the player's save data, such as puzzle completion, unlocked doors,
        one-time enemies, and collectable items"""
        return

    
    """
    === Auxiliary Functions ===
    """
    def display_text(self, text = "", icon = None, box = 4,
                     play_sound = True, char_sound = "text_2.wav"):
        """
        Display texts
        """
        self.player.stop()
        self.player.keyLock()
        self.speaking = True
        self.text = text
        self.boxType = box
        self.icon = icon
        if self.char_sound:
            self.char_sound = char_sound
        if play_sound:
            self.play_sound("text_open1.wav")

    def stop_dialogue(self):
        """
        End the dialogue routine.
        """
        self.speaking = False
        self.text = ""
        self.icon = None
        self.player.keyUnlock()
        
    def reset(self):
        """Reset the room"""
        return
    
    def initialize_room(self, player = None, position=vec(0,0), keep_bgm=False, place_enemies=True):
        """Initialize the room's objects, including the player, collision blocks, and enemies"""
        #   Play the next song or keep playing the same one #
        if keep_bgm:
            pass
        else:
            self.play_ost(self.bgm)

        if place_enemies:
            pass

        #   Initialize a new player if their is not one loaded  #
        if player is None:
            self.player = Player(position)
        else:
            self.player = player
        self.player.set_position(position)
        self.camera.position = self.player.position.copy()
        Drawable.updateOffset(self.camera, self.size)

        #   Load the enmies #
        self.load_enemies()

        #   Load the blocks #
        self.load_blocks()

        #   Load the doors  #
        self.load_doors()

        #   Load anything else  #
        self.load_progress()

        #   Finish Initialization   #
        self.initialized = True

    def unlock_door(self, door):
        self.play_sound("unlock.wav")
        self.remove(door)

    def spawn_reward(self):
        self.play_sound("room_clear.wav")
        self.drops.append(self.reward)

    def collect_reward(self):
        return
    
    def transport(self, room=None, position=vec(0,0), position_int = -1, keepBGM = False):
        """
        Transport the player to a different room.
        position -> 0-3 representing cardinal direction, or a specific coordinate
        keepBgm -> keeps the bgm
        """
        #   !!!!    #
        #   Moving down while being pushed into the next room by an
        #   Enemy will softlock you by making the room think you are transporting
        #   But not fading properly / letting display_manager know.
        if not self.transporting and not self.lock_transition:
            
            self.fade()

            self.transporting = True
            self.tra_room = room

            if position_int == -1:
                self.tra_pos = position
            elif position_int == 0:
                self.tra_pos = vec(16*9, 16*11)
            elif position_int == 1:
                self.tra_pos = vec(16*16, 16*6 - 8)
            elif position_int == 2:
                self.tra_pos = vec(16*9, 8)
            elif position_int == 3:
                self.tra_pos = vec(16*2, 16*6-8)
            else:
                self.tra_pos = position
                
            self.tra_keepBGM = keepBGM
            if not keepBGM:
                SoundManager.getInstance().fadeout_bgm()

    def remove(self, obj):
        """Remove an object from the room's references"""
        if obj in self.loaded_enemies:
            del self.loaded_enemies[self.loaded_enemies.index(obj)]

        elif obj in self.weapons:
            del self.weapons[self.weapons.index(obj)]

        elif obj in self.drops:
            del self.drops[self.drops.index(obj)]

        elif obj in self.blocks:
            del self.blocks[self.blocks.index(obj)]
        return

    def play_ost(self, music, play_intro = False):
        """Play a track from the ost"""
        if music != None:
            SoundManager.getInstance().play_ost(music, play_intro)

    def play_sound(self, sound):
        """Play a sound effect"""
        SoundManager.getInstance().playSFX(sound)

    def fade(self):
        """
        Initializes fadeout by locking
        player and setting self.fading to True
        """
        if self.player:
            self.player.keyLock()
        self.fading = True

    def finish_fade(self):
        """Finish fade and transition.
        Lets DisplayManager know to switch rooms"""
        self.fading = False
        self.readyToTransition = True

    def stopFadeIn(self):
        """
        Finish the fadeIn process.
        """
        self.whiting = False
        self.transLock = False
        self.fading = False
        self.area_fading = False
        self.player.keyUnlock()
        self.player.keyDownUnlock()

    def load_enemies(self):
        """Load the room's enemies"""
        #   Insert the boss at the top of the list
        if self.boss:
            self.loaded_enemies = [self.boss] + self.enemies
        else:
            self.loaded_enemies = self.enemies

    def create_shop(self) -> None:
        """Testing function: creates the Grotto Shop"""
        # === Grotto Tiles === #

        # == Corners == #
        t = [
            GrottoTile(vec(0,0), tile = "green_corner", row_offset=0),
        ]

        # == Left Edge == #
        for i in range(3, int(self.size[1]) // 16 - 3):
            t += [GrottoTile(vec(0, 16 * i), tile = "outer_tile", orientation="left", row_offset=0)]

            if i % 2 != 0:
                t += [
                    GrottoTile(vec(16, 16 * i), tile = "red_top_1", orientation="left", row_offset=0),
                    GrottoTile(vec(32, 16 * i), tile = "red_bottom_1", orientation="left", row_offset=0),
                ]
            else:
                t += [
                    GrottoTile(vec(16, 16 * i), tile = "green_top_1", orientation="left", row_offset=0),
                    GrottoTile(vec(32, 16 * i), tile = "green_bottom_1", orientation="left", row_offset=0),
                ]

        # == Right Edge == #
        for i in range(3, int(self.size[1]) // 16 - 3):
            t += [GrottoTile(vec(self.size[0] - 16, 16 * i), tile = "outer_tile", orientation="right", row_offset=0)]

            if i % 2 == 0:
                t += [
                    GrottoTile(vec(self.size[0] - 32, 16 * i), tile = "red_top_1", orientation="right", row_offset=0),
                    GrottoTile(vec(self.size[0] - 48, 16 * i), tile = "red_bottom_1", orientation="right", row_offset=0),
                ]
            else:
                t += [
                    GrottoTile(vec(self.size[0] - 32, 16 * i), tile = "green_top_1", orientation="right", row_offset=0),
                    GrottoTile(vec(self.size[0] - 48, 16 * i), tile = "green_bottom_1", orientation="right", row_offset=0),
                ]

        # == Top Edge == #
        for i in range(3, int(self.size[0]) // 16 - 3):
            t += [GrottoTile(vec(16 * i, 0), tile = "outer_tile", row_offset=0)]

            if i % 2 != 0:
                t += [
                    GrottoTile(vec(16 * i, 16), tile = "red_top_1",row_offset=0),
                    GrottoTile(vec(16 * i, 32), tile = "red_bottom_1", row_offset=0),
                ]
            else:
                t += [
                    GrottoTile(vec(16 * i, 16), tile = "green_top_1",  row_offset=0),
                    GrottoTile(vec(16 * i, 32), tile = "green_bottom_1", row_offset=0),
                ]

        # == Bottom Edge == #
        for i in range(3, int(self.size[0]) // 16 - 3):
            if i== 8 or i == 9 or i == 10:
                continue

            t += [GrottoTile(vec(16 * i, self.size[1] - 16), tile = "outer_tile", orientation = "up", row_offset=0)]

            if i % 2 != 0:
                t += [
                    GrottoTile(vec(16 * i, self.size[1] - 32), tile = "red_top_1", orientation = "up",row_offset=0),
                    GrottoTile(vec(16 * i, self.size[1] - 48), tile = "red_bottom_1",  orientation = "up",row_offset=0),
                ]
            else:
                t += [
                    GrottoTile(vec(16 * i, self.size[1] - 32), tile = "green_top_1",   orientation = "up",row_offset=0),
                    GrottoTile(vec(16 * i, self.size[1] - 48), tile = "green_bottom_1",  orientation = "up",row_offset=0),
                ]
     
        
        self._tiles += t

        # === Collision Blocks === #
        ##Left, Right
        for i in range(1,5):
            #Left
            self.blocks.append(IBlock((0, i*16), width=42))
            self.blocks.append(IBlock((0, i*16 + 16*7), width=42))

            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16), width=42))
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16 + 16*7), width=42))
            
        ##Bottom, Top
        for i in range(8):
            #Bottom
            self.blocks.append(IBlock((i*16, 19*10 - 8 - 16), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 19*10 - 8 - 16), height=42))
            
            #Top
            self.blocks.append(IBlock((i*16, 0), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 0), height=42))
        return

    def create_pool(self, position, width = 1, height = 1) -> None:
        pos = position.copy()
        max_x = 16 + (16 * width)
        max_y = 16 + (16 * height)

        # == Edge Tiles == #
        t = [
            GrottoTile(pos, tile = "water_tl"),
            GrottoTile(vec(pos[0] + max_x, pos[1]), tile = "water_tr"),

            

            GrottoTile(vec(pos[0], pos[1] + max_y), tile = "water_bl"),
            GrottoTile(vec(pos[0] + max_x, pos[1] + max_y), tile = "water_br"),
        ]

        # == Middle Tiles == #
        for y in range(1, height+1):
            for x in range(1, width+1):
                t += [GrottoTile(vec(pos[0] + 16 * x, pos[1] + 16 * y), tile = "water_mm")]
                
        for y in range(1, height+1):
            t += [
                GrottoTile(vec(pos[0], pos[1] + 16 * y), tile = "water_ml"),
                GrottoTile(vec(pos[0] + max_x, pos[1] + 16 * y), tile = "water_mr"),
            ]

        for x in range(1, width+1):
            t += [
                GrottoTile(vec(pos[0] + 16 * x, pos[1]), tile = "water_tm"),
                GrottoTile(vec(pos[0] + 16 * x, pos[1] + max_y), tile = "water_bm"),
            ]
        
        
        
        self._tiles += t

    def createSquare(self):
        ##Left, Right
        for i in range(1,5):
            #Left
            self.blocks.append(IBlock((0, i*16), width=42))
            self.blocks.append(IBlock((0, i*16 + 16*7), width=42))

            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16), width=42))
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16 + 16*7), width=42))

        ##Bottom, Top
        for i in range(8):
            #Bottom
            self.blocks.append(IBlock((i*16, 19*10 - 8 - 16), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 19*10 - 8 - 16), height=42))

            #Top
            self.blocks.append(IBlock((i*16, 0), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 0), height=42))


    def createVertical(self):
        ###Quadrant 1
        ##Left, Right
        for i in range(1,5):
            #Left
            self.blocks.append(IBlock((0, i*16), width=42))

            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16), width=42))
        
        ##Gap in range(5-8)
        ##Middle section
        for i in range(8,12):
            #Left
            self.blocks.append(IBlock((0, i*16), width=42))

            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16), width=42))
        
        ##Gap in range(12-15)
        ##Bottom section
        for i in range(15,19):
            #Left
            self.blocks.append(IBlock((0, i*16), width=42))

            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16), width=42))
        
        
        ##Bottom, Top
        for i in range(8):
            #Bottom
            self.blocks.append(IBlock((i*16, 19*16 - 8 - 18), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 19*16 - 8 - 18), height=42))

            #Top
            self.blocks.append(IBlock((i*16, 0), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 0), height=42))
    
    
    def createHorizontal(self, gap = False):
        ##Left, Right
        for i in range(1,5):
            #Left
            self.blocks.append(IBlock((0, i*16), width=42))
            self.blocks.append(IBlock((0, i*16 + 16*7), width=42))


            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16), width=42))
            self.blocks.append(IBlock((18*16 - 8 - 18, i*16 + 16*7), width=42))

        ##Bottom, Top
        for i in range(8):
            #Bottom
            self.blocks.append(IBlock((i*16, 19*10 - 8 - 16), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 19*10 - 8 - 16), height=42))

            #Top
            self.blocks.append(IBlock((i*16, 0), height=42))
            self.blocks.append(IBlock((i*16 +16*11, 0), height=42))

        ### Quadrant 2
        ##Left, Right
        for i in range(1,5):
            #Left
            self.blocks.append(IBlock((0 + 304, i*16), width=42))
            self.blocks.append(IBlock((0 + 304, i*16 + 16*7), width=42))

            #Right
            self.blocks.append(IBlock((18*16 - 8 - 18 + 304, i*16), width=42))
            self.blocks.append(IBlock((18*16 - 8 - 18 + 304, i*16 + 16*7), width=42))

        ##Bottom, Top
        for i in range(8):
            #Bottom
            self.blocks.append(IBlock((i*16 + 304, 19*10 - 8 - 16), height=42))
            self.blocks.append(IBlock((i*16 +16*11 + 304, 19*10 - 8 - 16), height=42))

            #Top
            self.blocks.append(IBlock((i*16 + 304, 0), height=42))
            self.blocks.append(IBlock((i*16 +16*11 + 304, 0), height=42))

    def createLava(self):
        ##Left, Right
        for i in range(1,5):
            #Left
            self.blocks.append(IBlock((0, i*16), width=26))
            self.blocks.append(IBlock((0, i*16 + 16*7), width=26))

            #Right
            self.blocks.append(IBlock((18*16 - 8, i*16), width=26))
            self.blocks.append(IBlock((18*16 - 8, i*16 + 16*7), width=26))

        ##Bottom, Top
        for i in range(8):
            #Bottom
            self.blocks.append(IBlock((i*16, 19*10 + 2), height=16))
            self.blocks.append(IBlock((i*16 + 16*11, 19*10 + 2), height=16))

            #Top
            self.blocks.append(IBlock((i*16, 0), height=16))
            self.blocks.append(IBlock((i*16 +16*11, 0), height=16))

    def set_doors(self, shape: str ="square", quadrants: int = 1):
        """(WIP)
        quadrants -> the number of square quandrants the room will have"""

        #   Build Square Quadrants  #
        if shape == "square":
            for i in range(quadrants):
                ###  Quadrant 1
                ##  Bottom
                if 0 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((16*8 + RESOLUTION[0] * i, 19*10 - 8 - 16), height=42))
                    self.blocks.append(IBlock((16*9 + RESOLUTION[0] * i, 19*10 - 8 - 16), height=42))
                    self.blocks.append(IBlock((16*10 + RESOLUTION[0] * i, 19*10 - 8 - 16), height=42))
        
                ##  Right - Also Middle
                if 1 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((16*16 + 6 + RESOLUTION[0] * i, 5*16), width=42))
                    self.blocks.append(IBlock((16*16 + 6 + RESOLUTION[0] * i, 6*16), width=42))
                    self.blocks.append(IBlock((16*16 + 6 + RESOLUTION[0] * i, 7*16), width=42))
        
                ##  Top
                if 2 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((16*8 + RESOLUTION[0] * i, 0), height=42))
                    self.blocks.append(IBlock((16*9 + RESOLUTION[0] * i, 0), height=42))
                    self.blocks.append(IBlock((16*10 + RESOLUTION[0] * i, 0), height=42))
        
                ##  Left
                if 3 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((0 + RESOLUTION[0] * i, 5*16), width=42))
                    self.blocks.append(IBlock((0 + RESOLUTION[0] * i, 6*16), width=42))
                    self.blocks.append(IBlock((0 + RESOLUTION[0] * i, 7*16), width=42))

        if shape == "lava":
            for i in range(quadrants):
                ###  Quadrant 1
                ##  Bottom
                if 0 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((16*8 + RESOLUTION[0] * i, 19*10 + 2), height=16))
                    self.blocks.append(IBlock((16*9 + RESOLUTION[0] * i, 19*10 + 2), height=16))
                    self.blocks.append(IBlock((16*10 + RESOLUTION[0] * i, 19*10 + 2), height=16))
        
                ##  Right - Also Middle
                if 1 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((16*17 + 8 + RESOLUTION[0] * i, 5*16), width=26))
                    self.blocks.append(IBlock((16*17 + 8 + RESOLUTION[0] * i, 6*16), width=26))
                    self.blocks.append(IBlock((16*17 + 8 + RESOLUTION[0] * i, 7*16), width=26))
        
                ##  Top
                if 2 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((16*8 + RESOLUTION[0] * i, 0), height=42))
                    self.blocks.append(IBlock((16*9 + RESOLUTION[0] * i, 0), height=42))
                    self.blocks.append(IBlock((16*10 + RESOLUTION[0] * i, 0), height=42))
        
                ##  Left
                if 3 + (i * 4) not in self.doors:
                    self.blocks.append(IBlock((0 + RESOLUTION[0] * i, 5*16), width=42))
                    self.blocks.append(IBlock((0 + RESOLUTION[0] * i, 6*16), width=42))
                    self.blocks.append(IBlock((0 + RESOLUTION[0] * i, 7*16), width=42))

        #   Build Vertical Quadrants    #
        elif shape == "vertical":
            if 0 not in self.doors:
                self.blocks.append(IBlock((8*16, self.size[1]-42), width = 48,height = 48))
            
            if 1 not in self.doors:        
                self.blocks.append(IBlock((self.size[0]-42, 5*16), width = 42, height = 48))
            
            if 2 not in self.doors:
                self.blocks.append(IBlock((8*16, 0), width = 48, height = 42))
            
            if 3 not in self.doors:
                self.blocks.append(IBlock((0, 5*16), width = 42, height = 48))
            
            if 5 not in self.doors:
                self.blocks.append(IBlock((self.size[0]-42, 16*12), width = 42, height = 48))
            
            if 7 not in self.doors:
                self.blocks.append(IBlock((0, 16*12), width = 42, height = 48))    

        #   Build Default Quadrants #
        else:
            if 0 not in self.doors:
                self.blocks.append(IBlock((8*16, self.size[1]-16)))
                self.blocks.append(IBlock((9*16, self.size[1]-16)))
                self.blocks.append(IBlock((10*16, self.size[1]-16)))
            else:
                self.blocks.append(IBlock((16*8-8, self.size[1]-16)))
                self.blocks.append(IBlock((16*10+8, self.size[1]-16)))
            
            if 1 not in self.doors:        
                self.blocks.append(IBlock((self.size[0]-24, 5*16)))
                self.blocks.append(IBlock((self.size[0]-24, 6*16)))
                self.blocks.append(IBlock((self.size[0]-24, 7*16)))
            else:
                self.blocks.append(IBlock((self.size[0]-24, 16*7+8)))
                self.blocks.append(IBlock((self.size[0]-24, 16*5-8)))
            if 2 not in self.doors:   
                self.blocks.append(IBlock((8*16, 0)))
                self.blocks.append(IBlock((9*16, 0)))
                self.blocks.append(IBlock((10*16, 0)))
            else:
                self.blocks.append(IBlock((8*16-8, 0)))
                self.blocks.append(IBlock((16*10+8, 0)))
            if 3 not in self.doors:
                self.blocks.append(IBlock((8, 5*16)))
                self.blocks.append(IBlock((8, 6*16)))
                self.blocks.append(IBlock((8, 7*16)))
                
            else:
                self.blocks.append(IBlock((8, 16*7+8)))
                self.blocks.append(IBlock((8, 16*5-8)))

    

    
    def check_memory(self):
        print("Enemies: " + str(len(self.loaded_enemies)) + "\n" + str(self.loaded_enemies), end="\n\n")
        print("Weapons:" + str(len(self.weapons)) + "\n" + str(self.weapons), end="\n\n")

    def draw(self, surf, draw_block_clollision = False) -> None:
        # self.check_memory()

        # === Draw Map Elements === #
        if self._tiles:
            self.floor.draw(surf)

            for t in self._tiles:
                t.draw(surf)

            
        else:
            #   Floor   #
            self.floor.draw(surf)

            #   Ground  #
            if self.ground:
                self.ground.draw(surf)

            #   Walls   #
            self.walls.draw(surf)



        # === Additional Drawing Layers === #
        #   Draw Layer 1    #
        #   Draw Layer 2    #
        #   Draw Layer 3    #
        #   Draw Layer 4    #
        #   Draw Layer 5    #

        # === Switches === #
        for s in self.switches:
            s.draw(surf)

        # === Blocks === #
        for b in self.blocks:
            b.draw(surf, drawBox = draw_block_clollision)

        # === NPCs === #
        for n in self.npcs:
            n.draw(surf)

        if self.shop_items:
            for s in self.shop_items:
                s.draw(surf)

        # === Drops === #
        for d in self.drops:
            d.draw(surf)

        # === Enemies === #
        for e in self.loaded_enemies:
            e.draw(surf)
        
        # === Player's Weapons === #
        for w in self.weapons:
            w.draw(surf)
        
        # === Player === #
        self.player.draw(surf)

        # === HUD === #
        if self.shopping:
            if not self.speaking:
                self.shop_hud.draw(surf)
            self.highlighter.draw(surf)

        else:
            self.hud.draw(surf, self.player)
            if self.draw_boss_health:
                self.bossHealthbar.draw(surf, self.boss.hp)
            if self.room_name:
                self.room_name.draw(surf)

    def handle_weapons(self):
        """Check if any of the player is using any of their weapons"""
        # Arrow
        if self.player.bullet != None:
            self.weapons.append(self.player.getBullet())
            self.player.bullet = None
            # self.play_sound("shoot.wav")


        # Flames
        if self.player.sword != None:
            self.weapons.append(self.player.getFlame())
            self.play_sound(self.player.swordSound)
            self.player.sword = None
        
        # Thunder clap
        if self.player.clap != None:
            self.weapons.append(self.player.getClap())
            self.play_sound(Clap.SOUND)
            self.player.clap = None
        
        # Gale slash
        if self.player.slash != None:
            self.weapons.append(self.player.getSlash())
            self.play_sound("plasma_shot.wav")
            self.player.slash = None
        
        # Blizzard
        if self.player.blizzard != None and self.player.blizzard not in self.weapons:
            self.weapons.append(self.player.getBlizzard())
            #self.play_sound("")

        if self.player.hook != None:
            self.weapons.append(self.player.getHook())
            self.player.hook = None

    def handle_buy(self) -> None:
        """This function assumes 4 items"""
        num_items = len(self.shop_items)

        for i in range(num_items):
            if self.highlighter.position[0] == self.shop_items[i].position[0]:
                text = self.shop_items[i].interact(buy=True)
                self.selected_item = self.shop_items[i]
                self.display_text(text, box=2, char_sound = self.shop_keeper.get_char_sound())
                return
            
    def handle_info(self) -> None:
        num_items = len(self.shop_items)
        
        for i in range(num_items):
            if self.highlighter.position[0] == self.shop_items[i].position[0]:
                text = self.shop_items[i].interact(info=True)
                self.display_text(text, box=2, play_sound=False, char_sound = self.shop_keeper.get_char_sound())
    
    def handle_shop(self) -> None:
        """Shopping Routine"""
        # === Buy an Item === #
        if self.selected_item != None and self.prompt_result:
            # Obtain the item
            self.play_sound("buck_2.wav")
            text = self.selected_item.buy()
            self.display_text(text, box=2)

            # Reset
            self.prompt_result = False
            self.selected_item = None

            return


        # === Quit Shopping === #
        if EM.performAction("element"):
            self.display_text(self.shop_keeper.get_exit_text(), box = 4,
                              play_sound=False, char_sound = self.shop_keeper.get_char_sound())
            self.shopping = False
            self.shop_keeper = None
            self.highlighter = None
            self.shop_hud = None

        elif EM.performAction("interact"):
            self.handle_buy()
            
        elif EM.performAction("shoot"):
            self.handle_info()

        elif EM.getCursorReady():
            # === Move Right === #
            if ACTIONS["right"]:
                # == Move to space 4 == #
                if self.highlighter.position[0] == 16*7:
                    EM.buffCursor()
                    self.play_sound("pause_cursor.wav")
                    self.highlighter.position[0] = 16*11

                # == Move to space 2 == #
                elif self.highlighter.position[0] == 16*4:
                    EM.buffCursor()
                    self.play_sound("pause_cursor.wav")
                    self.highlighter.position[0] = 16*7

                # == Move to space 3 == #
                elif self.highlighter.position[0] == 16*11:
                    EM.buffCursor()
                    self.play_sound("pause_cursor.wav")
                    self.highlighter.position[0] = 16*14
                    
            elif ACTIONS["left"]:
                if self.highlighter.position[0] == 16*11:
                    EM.buffCursor()
                    self.play_sound("pause_cursor.wav")
                    self.highlighter.position[0] = 16*7
                elif self.highlighter.position[0] == 16*14:
                    EM.buffCursor()
                    self.play_sound("pause_cursor.wav")
                    self.highlighter.position[0] = 16*11
                elif self.highlighter.position[0] == 16*7:
                    EM.buffCursor()
                    self.play_sound("pause_cursor.wav")
                    self.highlighter.position[0] = 16*4

    def handle_events(self) -> None:
        """Use the EventManager to handle input/output functionality"""
        # ==== Shopping ==== #
        if self.shopping:
            self.handle_shop()
            return
        
        # ==== Interact with Npcs ====  #
        for n in self.npcs:
            if self.player.interactable(n):
                n.set_interactable()
                if EM.performAction("interact"):
                    # Call the npc's interact function
                    n.interact()
                    
                    # Display the npc's text
                    text = n.get_text()
                    icon = n.get_icon()
                    self.display_text(text, icon, 2, char_sound = n.get_char_sound())

                    # Start shopping
                    if n.id == "shop":
                        self.shopping = True
                        self.shop_keeper = n
                        self.highlighter = Highlight(vec(16*4,16*4))
                        self.shop_hud = ShopDisplay(vec(16*4 - 8, 16*6))
                    
                    return
                                
                self.player.handle_events(n, self)
                self.handle_weapons()
                self.handle_collision()
                return
            
            elif n.interactable:
                n.interactable = False
                    
        self.player.handle_events()
        self.handle_weapons()
        self.handle_collision()

        
    

    """
    === Collision Detection ===
    """
    def block_collision(self):
        if self._tiles:
            for t in self._tiles:
                # if t.ignore_collision:
                #     continue
                if self.player.doesCollide(t):
                    if t.id == "water":
                        self.player.set_water()
                        break

                self.player.set_ground()

        for b in self.blocks:
            #   Projectile Collision    #
            if b.popProjectiles:
                for w in self.weapons:
                    if not w.hit:
                        if w.doesCollide(b):
                            if w.id == "arrow":
                                w.handleCollision(self, b)
                            elif w.id == "blizz":
                                pass
                            else:
                                w.handleCollision(self)

            #   Player Collision    #
            if self.player.doesCollide(b):
                #   Trigger Collision   #
                if isinstance(b, Trigger):
                    self.trigger_collision(b.id)

                elif isinstance(b, Lock):
                    if INV["keys"] >= 1:
                        INV["keys"] -= 1
                        self.unlock_door(b)

                    else:
                        if b.ready_to_display:
                            b.interact()
                            self.display_text("Looks like a door,\nbut it's locked.&&\nAre there any keys around?\n", box=2)
                        self.player.handleCollision(b)

                #   Block Collision #
                else:
                    self.player.handleCollision(b)

    def npc_collision(self):
        for n in self.npcs:
            if n.ignore_collision:
                continue
            #   Projectile Collision    #

            #   Player Collision    #
            if self.player.doesCollide(n):
                self.player.handleCollision(n)

    def weapon_collision(self, weapon, enemy):
        """Called when a weapon collides with an enemy"""
        enemy.handle_projectile_collision(weapon)
        if weapon.hit:
            ###   Display Damage  #
            damage = enemy.get_injury()

            if damage == 0:
                self.hud.add_number(vec(enemy.getCenterX(), enemy.position[1]), damage, row=0)
            elif damage < 0:
                self.hud.add_number(vec(enemy.getCenterX(), enemy.position[1]), damage * -1, row=2)
            else:
                self.hud.add_number(vec(enemy.getCenterX(), enemy.position[1]), damage, row=3)

            enemy.reset_injury()

        weapon.handleCollision(self)

    def handle_collision(self):
        #   Enemies   #
        for e in self.loaded_enemies:
            if e.ignore_collision:
                continue
            if self.player.doesCollide(e):
                if e.handle_player_collision(self.player):
                    self.player.handleCollision(e)

            ##   Weapons on Enemies  #
            for w in self.weapons:
                if e.collides_with_projectile(w):
                    self.weapon_collision(w, e)

            ##  Blocks on Enemies
            if e.handle_block_collision:
                for b in self.blocks:
                    if e.collides_with_block(b):
                        e.bounce(b)
                        
        #   Drops / Pickups #
        for d in self.drops:
            if not d.ignore_collision:
                if self.player.doesCollide(d):
                    self.remove(d)
                    self.drop_count -= 1
                    self.hud.addObject(d.image)
                    display_text = d.interact(self.player)
                    if display_text != None and display_text != "":
                        self.display_text(display_text, box=2)
                    if d.is_reward:
                        self.collect_reward()

        #   Terrain #
        #   Blocks  #
        self.block_collision()
        self.npc_collision()
        # AE.lockCollision(self)



    """
    === Updating ===
    """
    def bsl(self, music):
        """
        Boss script load (bsl) para Cave Story.
        Loads up the boss fight.
        """
        self.pause_lock = True
        self.boss_theme = music
        self.player.keyLock()
        self.bossHealthbar = BossHealth(enemyHealth= self.boss.hp)
        self.fighting_boss = True
        self.draw_boss_health = True
        if self.boss_theme != None:
            self.play_ost(self.boss_theme, True)



    def get_camera_blend(self, target_x, target_y, seconds, base_rate=5):
        """Return a time-based blend that grows with camera-to-target distance."""
        distance = math.hypot(
            target_x - self.camera.position[0],
            target_y - self.camera.position[1]
        )
        rate = base_rate + distance / 100
        return 1 - math.exp(-rate * seconds)

    def update_camera(self, seconds) -> None:
        """ 
        if self.camera.position[0] == 0:
            return
        elif self.camera.position[0] == 912:m
            return """
        # self.camera.position[0] = self.player.position[0] - (self.camera.getSize()[0] // 2)
        # self.camera.position[1] = self.player.position[1] - (self.camera.getSize()[1] // 2)

        # self.camera.position[0] = int(self.player.position[0]) + (self.player.get_width() // 2)
        # self.camera.position[1] = int(self.player.position[1]) + (self.player.get_height() // 2)

        # Lock the camera once the player reaches the top room
        

        # Set the target coordinates and blend value
        #
        # These settings depend on the room.
        # For Intro_1, we only lock the camera for the
        # puzzle at the top of the room.
        # So we set target_x and target_y accordingly.
        if self.camera_lock_active:
            pass
        else:
            # Set the target coordinates and the blend value
            target_x = int(self.player.position[0]) - (self.camera.getSize()[0] // 2) + 8
            target_y = int(self.player.position[1]) - (self.camera.getSize()[1] // 2)
        
        # blend = (
        #     self.get_camera_blend(target_x, target_y, seconds)
        #     if self.camera_lock_transition else 1
        # )

        blend = self.get_camera_blend(target_x, target_y, seconds, base_rate = 5)

        self.camera.position[0] += (target_x - self.camera.position[0]) * blend
        self.camera.position[1] += (target_y - self.camera.position[1]) * blend

        # Snap the camera in place once it catches up to the player
        if abs(target_x - self.camera.position[0]) < 0.5:
            self.camera.position[0] = target_x
        if abs(target_y - self.camera.position[1]) < 0.5:
            self.camera.position[1] = target_y

        Drawable.updateOffset(self.camera, self.size)




    def update(self, seconds, update_enemies = True, update_weapons = True) -> None:
        if not self.initialized:
            return
        
        # === Animate the Map Elements === #
        if self._tiles:
            for t in self._tiles:
                t.update(seconds)

        else:
            #   Floor   #
            self.floor.update(seconds)
            
            #   Walls   #
            self.walls.update(seconds)
        
        #   Draw Layer 1    #
        #   Draw Layer 2    #
        #   Draw Layer 3    #
        #   Draw Layer 4    #
        #   Draw Layer 5    #
        

        # === Blocks === #
        for b in self.blocks:
            if b._update:
                b.update(seconds)

        # === Npcs === #
        #   NPCs    #
        for n in self.npcs:
            n.update(seconds)


        # === Shop === #
        # Shop Display #
        if self.shop_items:
            for s in self.shop_items:
                s.update(seconds)


        # === Drops === #
        if not self.speaking:
            for d in self.drops:
                d.update(seconds)
                if d.disappear:
                    self.remove(d)
                    self.drop_count -= 1

        #   Numbers + Hud   #
        self.hud.update(seconds, self.player)

        #   Start the boss fight
        if self.draw_boss_health:
            if self.bossHealthbar.initializing:
                self.bossHealthbar.update(seconds)
                if not self.bossHealthbar.initializing:
                    self.player.keyUnlock()
                    self.pause_lock = False
                    # self.boss.moving = True
                    self.boss.ignore_collision = False

        self.update_camera(seconds)

        #   Player's Weapons    #
        if update_weapons:
            for w in self.weapons:
                w.update(seconds, self)

        #   Enemies #
        if update_enemies:
            for e in self.loaded_enemies:

                e.update(seconds, self.player)

                ##  Enemy Death ##
                if e.dead:
                    if self.player.hp == INV["max_hp"]:
                        drop = e.get_money()

                    else:
                        drop = e.get_drop()

                    if drop:
                        self.drop_count += 1
                        self.drops.append(drop)

                    del self.loaded_enemies[self.loaded_enemies.index(e)]

                # == Spawn Enemy Projectiles == #
                elif e.spawning:
                    p = e.get_spawned_objects()
                    if p:
                        self.loaded_enemies += p

        # === Spawn the room's Reward === #
        if self.has_reward:
            if not self.reward_spawned and len(self.loaded_enemies) == 0:
                self.spawn_reward()
                self.reward_spawned = True

        #   Player  #
        self.player.update(seconds)

        # === Shopping === #
        if self.shopping:
            self.highlighter.update(seconds)
            self.shop_hud.update(seconds)
