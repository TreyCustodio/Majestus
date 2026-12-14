from gameObjects import *
from gameObjects.player import RESOLUTION
from utils import RESOLUTION

from . import chapel
"""
Contains Map data for Scorching Fields
"""

class FlameEngine(MajestusEngine):
    """Abstract framework for rooms in the Flame Region"""
    def __init__(self, size=RESOLUTION, enemies=[], max_enemies=0, npcs=[], bgm="01", room_dir="", roomId=-1, has_ground=False):
        super().__init__(size, enemies, max_enemies, npcs, bgm, room_dir, roomId, has_ground)

    def load_doors(self):
        self.set_doors("lava")

    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createLava()

    def play_ost(self, name, intro=True):
        if name != None:
            SoundManager.getInstance().play_ost(name, True)
            


class Flame_0(FlameEngine):
    def __init__(self):
        super().__init__(
            room_dir="fields_entrance",
            bgm = None,
            enemies = [],
            npcs = [
                Geemer(COORD[4][3], text = SPEECH["flame_entrance_geemer"])
            ]
        )
        self.doors = [2,3]
        self.trigger1 = Trigger(door = 3, id = 1)
        self.trigger2 = Trigger(door = 2, id = 2)
        self.trigger3 = Trigger(vec(16*13 - 2, 16*5), width = 20, height = 12, id = 3)
        
        # self.motionTick = 0
        # self.motionTimer = 0.0
        # self.geemer = Geemer(COORD[4][3], text = SPEECH["flame_entrance_geemer"])
        # self.spawning = [self.geemer,
        #                     Geemer((COORD[15][6]), text = SPEECH["flame_entrance_geemer2"])
        # ]
        # self.enemies = [Baller(COORD[8][10]),
        #                 Baller(COORD[10][10], 1)]

    def load_blocks(self):
        self.blocks.append(self.trigger1)
        self.blocks.append(self.trigger2)

        self.createLava()
    
    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Flame_1, position=vec(16*16, 16*6), keepBGM=False)
        elif trigger_id == 2:
            self.transport(chapel.Grand_Chapel, position=vec(16*9, 16*11), keepBGM=False)

    def load_progress(self):
        return

    # def update(self, seconds):
    #     super().update(seconds)
    #     if self.motionTick == 0:
    #         self.geemer.position[0] += 0.2
    #     elif self.motionTick == 1:
    #         pass
    #     elif self.motionTick == 2:
    #         self.geemer.position[0] -= 0.2
    #     elif self.motionTick == 3:
    #         pass
    #     """ elif self.motionTick == 2:
    #         self.geemer.position[0] -= 0.2
    #     elif self.motionTick == 3:
    #         self.geemer.position[1] -= 0.2 """
    #     self.motionTimer += seconds
    #     if self.motionTimer >= 2.0:
    #         self.motionTimer = 0.0
    #         self.motionTick += 1
    #         self.motionTick %= 4





class Flame_1(FlameEngine):
    def __init__(self):
        super().__init__(
            bgm = "06",
            room_dir = "fields_1",
            enemies = [
                Flapper(vec(16*2, 16*4)),
                Fire_Flapper(vec(16*6, 16*4)),
                Flapper(vec(16*10, 16*4)),
                Fire_Flapper(vec(16*14, 16*4)),

            ]
        )

        self.doors = [1,2,3]
        self.trigger1 = Trigger(door=1, id = 1)
        self.trigger2 = Trigger(door = 2, id = 2)
        self.trigger3 = Trigger(door = 3, id = 3)
        self.triggers = [self.trigger1, self.trigger2, self.trigger3]

        # self.obstacles = [
        #     Boulder((16*2 -10, 16*4 - 8)),
        #     Boulder((16*4 -10, 16*6 - 8)),
        #     Boulder((16*2 -10, 16*7 + 8))
        #     ]

    def load_progress(self):
        return

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Flame_0, position=vec(16*3, 16*5), keepBGM=False)
        elif trigger_id == 2:
            self.transport(Flame_2, vec(16*9, 16*9), keepBGM=True)
        elif trigger_id == 3:
            pass





class Flame_2(FlameEngine):
    def __init__(self):
        super().__init__(bgm = "06",
                         room_dir="fields_2",
                         enemies = [
                             Fire_Flapper(vec(16*9, 16*9)),
                         ])
        
        self.doors = [0,2,3]
        self.trigger1 = Trigger(door = 0, id = 1)
        self.trigger2 = Trigger(door = 2, id = 2)
        self.trigger3 = Trigger(door = 3)
        self.triggers = [self.trigger1, self.trigger2, self.trigger3]
        

        # self.portal = Portal(COORD[9][6], 0)
        # self.chest = Chest(COORD[9][9], SPEECH["first_bombo"], ICON["bombo"])
        
        # self.obstacles = [Boulder((16*2 -10, 16*4 - 8)),
        #     Boulder((16*4 -10, 16*6 - 8)),
        #     Boulder((16*2 -10, 16*7 + 8))
        #     ]
        

    def load_progress(self):
            return
    
    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Flame_1, position=vec(16*9, 16*2), keepBGM=True)
        elif trigger_id == 2:
            self.transport(Flame_S1, position=vec(16*9, 16*8), keepBGM=False)
        elif trigger_id == 3:
            pass






class Flame_3(FlameEngine):
    def __init__(self):
        super().__init__(bgm="06",
                         room_dir="fields_3",
                         enemies=[])
        
        # self.enemies = [Mofos(direction=0), Mofos(direction=2), Baller(direction=1), Baller(direction=3),
        #                 Mofos(direction = 0), Mofos(direction = 2)]
        # self.npcs = [
        #                 #Bopper(COORD[9][3]),
        #                 #Bopper(COORD[5][5]),
        #                 #Bopper(COORD[13][5])
        #                 ]

        
        #self.chest = Chest(COORD[13][9], SPEECH["bombo_expansion"], ICON["bombo"])
        # self.spawning = [
        #     #Sign(COORD[7][9], SPEECH["boppers"]),
        #     #self.chest
        # ]
        # self.obstacles = [
        #     #Boulder((16*12 + 8, 16*9 - 8))
        # ]

        self.doors = [0, 1]

        self.trigger1 = Trigger(door = 1)
        self.trigger2 = Trigger(door = 0)

        self.triggers = [
            self.trigger1, self.trigger2
        ]

    def load_progress(self):
                return
        
    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Flame_1, position=vec(16*9, 16*2), keepBGM=True)
        elif trigger_id == 2:
            self.transport(Flame_S1, position=vec(16*9, 16*8), keepBGM=False)
        elif trigger_id == 3:
            pass




class Flame_5(FlameEngine):
    def __init__(self):
        super().__init__(bgm="06",
                         room_dir="fields_5",
                         enemies = [],)
        
        #self.enemies = [FireFlapper(), Mofos(), FireFlapper(), GremlinB()]
        # self.npcs = [Bopper(COORD[9][3]),
        #                 Bopper(COORD[5][5]),
        #                 Bopper(COORD[13][5])]

        # self.chest = Chest(COORD[13][9], SPEECH["bombo_expansion"], ICON["bombo"])
        # self.spawning = [
        #     Sign(COORD[7][9], SPEECH["boppers"]),
        #     self.chest
        # ]
        # self.obstacles = [
        #     Boulder((16*12 + 8, 16*9 - 8))
        # ]

        self.doors = [0]
        self.trigger1 = Trigger(door = 0)
        self.triggers = [self.trigger1]

    def load_progress(self):
        return
            
    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Flame_1, position=vec(16*9, 16*2), keepBGM=True)
        elif trigger_id == 2:
            self.transport(Flame_S1, position=vec(16*9, 16*8), keepBGM=False)
        elif trigger_id == 3:
            pass









class Flame_S1(MajestusEngine):
    def __init__(self):
        super().__init__(
            bgm="15",
            room_dir="fields_shop_1"
        )
        self.trigger1 = Trigger(vec(16*9, 16*10), id = 1)
        self.triggers = [
            self.trigger1
        ]
        # self.bgm = "Nujabes_Decade.mp3"
        # self.ignoreClear = True
        # self.max_enemies = 0
        # self.enemyPlacement = 0
        # self.background = Level("dispensary_flame.png")
        # self.potion = Potion(vec(16*6, 16*7-8))
        # self.smoothie = Smoothie(vec(16*6, 16*4+8))
        # self.emblem = ChanceEmblem(vec(16*12, 16*7 - 8))
        # self.syringe = Syringe(vec(16*12, 16*4+8))
        # self.spawning = [
        #     Geemer(vec(16*9-4, 16*3), text="How's it going, man?&&\nSee anything ya like?&&\n",color = 1),
        #     self.potion,
        #     self.smoothie,
        # ]

    def load_progress(self):
            return
    
    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createSquare()

    def load_doors(self):
        self.set_doors("square")
    
    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Flame_2, position=vec(16*9, 16*1), keepBGM=False)
        elif trigger_id == 2:
            self.transport(Flame_2, vec(16*9, 16*9), keepBGM=False)
        elif trigger_id == 3:
            pass

    # #override
    # def createBlocks(self):
    #     self.createStore()
    
    # def handlePrompt(self):
    #     if self.selectedItem == "syringe":
    #         self.spawning.pop(self.spawning.index(self.syringe))
    #     elif self.selectedItem == "emblem":
    #         self.spawning.pop(self.spawning.index(self.emblem))
    #     self.handleStorePrompt()
    # #override
    # def blockCollision(self):
    #     for b in self.blocks:
    #         self.projectilesOnBlocks(b)
    #         self.enemyCollision(b)
    #         if self.player.doesCollide(b):
    #             if b == self.trigger1:
    #                 self.transportPos(Flame_4, vec(16*13 + 8, 16*6), keepBGM=True)
    #             else:
    #                 self.player.handleCollision(b)

    # def initializeRoom(self, player=None, pos=None, keepBGM=False, placeEnemies=True):
    #     if not INV["syringe"]:
    #         if self.syringe not in self.spawning:
    #             self.spawning.append(self.syringe)
    #     if not INV["chanceEmblem"]:
    #         if self.emblem not in self.spawning:
    #             self.spawning.append(self.emblem)
    #     super().initializeRoom(player, pos, keepBGM, placeEnemies)