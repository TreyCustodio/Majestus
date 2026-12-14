from gameObjects import *
"""
Map Data for Frigid Isles

~
~
"""
from gameObjects import *
from gameObjects.player import RESOLUTION
from utils import RESOLUTION, TRANSPORT_POSITIONS

from . import chapel


class IceEngine(MajestusEngine):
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


class Ice_1(IceEngine):
    def __init__(self):
        super().__init__(
            room_dir = "frigid_1",
            enemies = [],
            bgm = "08",
        )

        self.doors = [0]
        self.toChapel = Trigger(door = 0, id = "chapel")

        self.blocks += [
            self.toChapel
        ]
        # self.torch1 = Torch((COORD[7][5]), lit = False)
        # self.torch2 = Torch((COORD[11][5]), lit = False)

        # self.chest = Chest(COORD[9][3], text = SPEECH["david"])
        # self.spawning.append(self.chest)
        # self.weightedSwitch = WeightedSwitch((16*9,16*8))
        # self.switches.append(self.weightedSwitch)
        # self.blockP = PushableBlock((16*6,16*8))
        # self.david = David(COORD[9][6], boss = True)
        # #self.david.hp = 1
        # self.portal = Portal(COORD[9][6], 1)
        # self.torches.append(self.torch1)
        # self.torches.append(self.torch2)

    def load_blocks(self):
        self.createSquare()

    def trigger_collision(self, trigger_id):
        if trigger_id == "chapel":
            self.transport(chapel.Grand_Chapel, position=vec(16*9, 16*2), keepBGM=False)
            return
            self.transport(Wavering_2, position=vec(16*28, 16*11), keepBGM=True)

    def load_progress(self):
        self.display_text("You're a bitch.\n")
        return
    
    def load_doors(self):
        self.set_doors("square")
