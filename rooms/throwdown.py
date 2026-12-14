from gameObjects import *
from gameObjects.player import RESOLUTION
from utils import RESOLUTION, TRANSPORT_POSITIONS

from . import chapel

class ThunderEngine(MajestusEngine):
    def __init__(self, size=RESOLUTION, enemies=[], max_enemies=0, npcs=[], bgm="01", room_dir="", roomId=-1, has_ground=False):
            super().__init__(size, enemies, max_enemies, npcs, bgm, room_dir, roomId, has_ground)

    def load_blocks(self):
        self.createLava()

    def load_doors(self):
        self.set_doors("lava")

    def play_ost(self, name, intro=True):
        if name != None:
            SoundManager.getInstance().play_ost(name, False)

    def load_progress(self):
        return



class Thunder_1(ThunderEngine):
    def __init__(self):
        super().__init__(
            room_dir="thunder_1",
            bgm="10"
        )

        self.doors = [3, 0, 2]
        self.toChapel = Trigger(door = 2, id = "toChapel")
        self.trigger = Trigger(door = 0, id = 0)
        # self.trigger2 = Trigger(door=2, id = 2)

        self.blocks += [
            self.toChapel, self.trigger,
            # self.trigger2
        ]

        self.geemer = Geemer((16*2, 16*5-8), text = SPEECH["menu_reminder"])
        self.geemer2 = Geemer(COORD[9][6], text = SPEECH["thunder_1"])
        self.geemer3 = Geemer((16*9-4, 16), text = SPEECH["thunder_2"], hungry = True, feedText=SPEECH["thunder_fead"])
        self.geemer3.framesPerSecond = 1

        self.npcs = [
            self.geemer, self.geemer2, self.geemer3
        ]


        # for j in range(1,12):
        #     for i in range(2,17):
        #         self.tiles.append(Tile((i*16, j*16)))

        #self.trigger1 = Trigger(door = 0)
    
        
        # super().initializeRoom(player, pos, keepBGM)
    
    #override
    def trigger_collision(self, trigger_id):
        if trigger_id == "toChapel":
            self.transport(chapel.Grand_Chapel, vec(16*47, 16*10), keepBGM=False)
        elif trigger_id == 0:
            return
            self.transport(Thunder_2, TRANSPORT_POSITIONS["top"], keepBGM=True)
        # elif trigger_id == 2:
        #     self.transport(Thunder_3, TRANSPORT_POSITIONS["bottom"], keepBGM=True)





class Thunder_2(ThunderEngine):
    def __init__(self):
        super().__init__()
        self.bgm = "voyager.mp3"
        self.ignoreClear = False
        self.max_enemies = 8
        self.enemyPlacement = 2
        self.background = Level("thunder_2.png")
        self.doors = [2]
        
        self.chest = Chest(COORD[9][6], SPEECH["plant"], ICON["plant"])
        
        self.trigger = Trigger(door = 2)
        self.enemies = [
            ThunderFlapper(),ThunderFlapper(),ThunderFlapper(),ThunderFlapper(),
            IceFlapper(),IceFlapper(),IceFlapper(),IceFlapper()
        ]

        self.npcs = [
            Dummy(COORD[7][6]),
            Dummy(COORD[9][4]),
            Dummy(COORD[11][6]),
            Dummy(COORD[9][8])
        ]
        self.tiles = [
            Tile(COORD[7][4]),Tile(COORD[8][4]),Tile(COORD[9][4]), Tile(COORD[10][4]),Tile(COORD[11][4]),
            Tile(COORD[7][5]),Tile(COORD[8][5]),Tile(COORD[9][5]), Tile(COORD[10][5]),Tile(COORD[11][5]),
            Tile(COORD[7][6]),Tile(COORD[8][6]),Tile(COORD[9][6]), Tile(COORD[10][6]),Tile(COORD[11][6]),
            Tile(COORD[7][7]),Tile(COORD[8][7]),Tile(COORD[9][7]), Tile(COORD[10][7]),Tile(COORD[11][7]),
            Tile(COORD[7][8]),Tile(COORD[8][8]),Tile(COORD[9][8]), Tile(COORD[10][8]),Tile(COORD[11][8])
            #Tile(COORD[8][4]),Tile(COORD[9][4]), Tile(COORD[10][4]),
            #Tile(COORD[8][4]),Tile(COORD[9][4]), Tile(COORD[10][4]),

        ]
        

        #self.trigger1 = Trigger(door = 0)
    

    def initializeRoom(self, player=None, pos=None, keepBGM=False):
        
        super().initializeRoom(player, pos, keepBGM)
    
    
    #override
    def createBlocks(self):
        self.blocks.append(self.trigger)
        
            
    def handleClear(self):
        self.spawning.append(self.chest)

    #override
    def blockCollision(self):
        for b in self.blocks:
            self.enemyCollision(b)
            self.projectilesOnBlocks(b)
            if self.player.doesCollide(b):
                if b == self.trigger:
                    self.transport(Thunder_1, 0, keepBGM=True)
                else:
                    self.player.handleCollision(b)


class Thunder_3(AbstractEngine):
    def __init__(self):
        super().__init__()
        self.bgm = "voyager.mp3"
        self.ignoreClear = True
        self.resetting = True
        self.max_enemies = 26
        self.enemyPlacement = 0
        self.background = Level("thunder_3.png")
        self.doors = [0]
        
        
        
        self.trigger = Trigger(door = 0)
        
        self.portal = Portal(COORD[9][6], 2)
        self.blocks.append(self.portal)
        self.sign = Sign(COORD[9][3], text = SPEECH["thunder_sign"])
        self.spawning.append(self.sign)
        self.enemies = [
            Dummy(COORD[7][8]),
            Dummy(COORD[8][8]),
            Dummy(COORD[9][8]),
            Dummy(COORD[10][8]),
            Dummy(COORD[11][8]),

            Dummy(COORD[7][7]),
            Dummy(COORD[8][7]),
            Dummy(COORD[9][7]),
            Dummy(COORD[10][7]),
            Dummy(COORD[11][7]),

            Dummy(COORD[7][6]),
            Dummy(COORD[8][6]),
            Dummy(COORD[10][6]),
            Dummy(COORD[11][6]),

            Dummy(COORD[7][5]),
            Dummy(COORD[8][5]),
            Dummy(COORD[9][5]),
            Dummy(COORD[10][5]),
            Dummy(COORD[11][5]),

            Dummy(COORD[7][4]),
            Dummy(COORD[8][4]),
            Dummy(COORD[9][4]),
            Dummy(COORD[10][4]),
            Dummy(COORD[11][4]),

            GremlinB(COORD[2][9], direction = 1),
            GremlinB(COORD[16][9], direction = 3),
            GremlinB(COORD[2][2], direction = 1),
            GremlinB(COORD[16][2], direction = 3)
        ]
        self.tiles = [
            Tile(COORD[7][4]),Tile(COORD[8][4]),Tile(COORD[9][4]), Tile(COORD[10][4]),Tile(COORD[11][4]),
            Tile(COORD[7][5]),Tile(COORD[8][5]),Tile(COORD[9][5]), Tile(COORD[10][5]),Tile(COORD[11][5]),
            Tile(COORD[7][6]),Tile(COORD[8][6]), Tile(COORD[10][6]),Tile(COORD[11][6]),
            Tile(COORD[7][7]),Tile(COORD[8][7]),Tile(COORD[9][7]), Tile(COORD[10][7]),Tile(COORD[11][7]),
            Tile(COORD[7][8]),Tile(COORD[8][8]),Tile(COORD[9][8]), Tile(COORD[10][8]),Tile(COORD[11][8])
            #Tile(COORD[8][4]),Tile(COORD[9][4]), Tile(COORD[10][4]),
            #Tile(COORD[8][4]),Tile(COORD[9][4]), Tile(COORD[10][4]),

        ]
        

        #self.trigger1 = Trigger(door = 0)


    def initializeRoom(self, player=None, pos=None, keepBGM=False):
        
        super().initializeRoom(player, pos, keepBGM)


    #override
    def createBlocks(self):
        self.blocks.append(self.trigger)
        
            

    #override
    def blockCollision(self):
        for b in self.blocks:
            self.enemyCollision(b)
            self.projectilesOnBlocks(b)
            if self.player.doesCollide(b):
                if b == self.trigger:
                    self.transport(Thunder_1, 2, keepBGM=True)
                elif b == self.portal:
                    self.transport(Grand_Chapel, 0)
                else:
                    self.player.handleCollision(b)

    def update(self, seconds):
        super().update(seconds)
        self.portal.update(seconds)