from gameObjects import *
from gameObjects.player import RESOLUTION
from utils import RESOLUTION, TRANSPORT_POSITIONS, get_door_position

from . import grotto, fields, throwdown, isles

class ChapelEngine(MajestusEngine):
    def __init__(self, size=RESOLUTION, enemies=[], max_enemies=0, npcs=[],
                 bgm="01", room_dir="", roomId=-1,
                 has_ground=False,
                 has_reward = False,
                 reward = None,
                 room_name = ""
                 ):
            super().__init__(size, enemies, max_enemies, npcs, bgm, room_dir, roomId, has_ground,
                             has_reward=has_reward, reward=reward,
                             room_name=room_name
                             )

    def load_blocks(self):
        self.createLava()

    def load_doors(self):
        self.set_doors("lava")

    def play_ost(self, name, intro=True):
        if name != None:
            SoundManager.getInstance().play_ost(name, False)

    def load_progress(self):
        return


class Entrance(ChapelEngine):
    def __init__(self):
        super().__init__(
            room_dir = "entrance",
            size=vec(RESOLUTION[0], RESOLUTION[1] * 2),
            bgm=None,
            npcs = [],
            enemies = []
        )


        # self.healthBarLock = True
        # self.bgm = "droplets.mp3"
        # self.ignoreClear = True
        # self.max_enemies = 0
        # self.enemyPlacement = 0

        # self.trigger1 = Trigger(door = 2, id = 1)
        print(vec(*get_door_position(self.size, "top")))
        self.trigger1 = Trigger(vec(*get_door_position(self.size, "top", 48, 16)), id = 1, width=48)

        self.trigger0 = Trigger(vec(*get_door_position(self.size, "bottom", 48, 16)), id = "grotto", width = 48)
        self.blocks += [
                    self.trigger1,
                    self.trigger0
        ]
        self.doors = [0,2]
        
        self.npcs = [
            Jeemer_Entrance((16*8, 16*7))
        ]

    def load_blocks(self):
        self.createLava()
    
    def trigger_collision(self, trigger_id):
        # To chapel
        if trigger_id == 1:
            self.transport(Intro_1, position=get_exit_position(room_size=vec(RESOLUTION[0] * 2, RESOLUTION[1] * 2), exit_door_position=0),
                                       keepBGM=False)

            # self.transport(Intro_1, position=vec(16*9, 16*11), keepBGM=False)
        
        # Back to grotto
        elif trigger_id == "grotto":
            self.transport(grotto.Wavering_3, position=vec(16*9, 8), keepBGM=False)
        
        return

    def update_camera(self, seconds):
        if self.cutscene:
            target_x = int(self.player.position[0]) - (self.camera.getSize()[0] // 2) + 8
            target_y = int(self.player.position[1]) - (116)
            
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
        else:
            super().update_camera(seconds)

        
    def update(self, seconds, update_enemies=True, update_weapons=True):
        super().update(seconds, update_enemies, update_weapons)
        if FLAGS[20]:
            if self.cutscene and not self.speaking:
                print("stop")
                self.cutscene = False

        if not FLAGS[20] and self.player.position[1] <= 16*9:
            FLAGS[20] = True
            self.display_text(SPEECH["intro_geemer"], box=2, char_sound="geemer_1.wav")
            self.cutscene = True

        





class Intro_1(ChapelEngine):
    def __init__(self):

        """
        Initial conditions
        """
        super().__init__(
            size = vec(RESOLUTION[0] * 2, RESOLUTION[1] * 2),
            room_dir = "intro_1",
            bgm="04",
            enemies=[],
            npcs = [],
            # room_name = "name.png"

        )

        # self.itemsToCollect = 1
        # self.roomId = 1
        # #Music
        # self.bgm = "Furious_Anger.mp3"
        # #Puzzle conditions
        # self.enemyPlacement = 0
        # self.max_enemies = 2
        
        """
        Camera
        """
        # self.camera_lock_y = self.size[1] / 2 - 32

        """
        Puzzle objects
        """
        #Blocks
        self.block = LockBlock((144,80))#Locked block
        self.block1 = Block((144,64),(5,4))#Middle disappearing block
        self.block2 = Block((128,64),(5,4))#Left
        self.block3 = Block((160,64),(5,4))#Right
        
        self.blockP = PushableBlock((16*6,16*8))#PushableBlock((96, 112))#Pushable Block
        
        self.rblock1 = Block((16*3, 16*5), (5,2))
        self.rblock2 = Block((16*5, 16*5), (5,2))
        self.rblock3 = Block((16*4, 16*6), (5,2))
        self.rblock4 = Block((16*11, 16*5), (5,2))
        self.rblock5 = Block((16*12, 16*6), (5,2))
        self.rblock6 = Block((16*14, 16*5), (5,2))
        self.rblock7 = Block((16*13, 16*6), (5,2))

        self.gblock1 = Block((16*8, 16*5), (5,3))
        self.gblock2 = Block((16*8, 16*6), (5,3))
        self.gblock3 = Block((16*9, 16*6), (5,3))
        self.gblock4 = Block((16*10, 16*6), (5,3))
        self.gblock5 = Block((16*10, 16*5), (5,3))
        
        self.yblock1 = Block((144,16*1), (5,5))
        self.yblock2 = Block((144-16,16*1), (5,5))
        self.yblock3 = Block((144+16,16*1), (5,5))

        self.blocks += [
            # self.block,
            # self.block1,
            # self.block2,
            # self.block3,

            self.blockP,

            self.rblock1,
            self.rblock2,
            self.rblock3,
            self.rblock4,
            self.rblock5,
            self.rblock6,
            self.rblock7,

            # self.gblock1,
            # self.gblock2,
            # self.gblock3,
            # self.gblock4,
            # self.gblock5,

            # self.yblock1,
            # self.yblock2,
            # self.yblock3
        ]

        self.trigger1 = Trigger(door = 0, id = 0)
        self.trigger2 = Trigger(door = 2, id = 1)

        self.trigger1.position[1] *=2
        
        # self.trigger2.position[1] -= 6
        self.blocks += [
            self.trigger1, self.trigger2
        ]
        
        self.doors = [0,2]
        # #add self.yblock1-3 back
        # self.blocks = [self.trigger1,  self.trigger2, 
        #                 self.block, self.block1, self.block2, self.block3,
        #                 #self.yblock1, self.yblock2, self.yblock3,
        #                 self.rblock1, self.rblock2, self.rblock3]

        # Switches
        self.weightedSwitch = WeightedSwitch((16*4,16*10))
        self.lockedSwitch = LockedSwitch(COORD[7][6])
        self.lightSwitch = LightSwitch(COORD[11][6])
        self.timedSwitch = TimedSwitch((16*14,16*10))
        self.switch = Switch((16*15,16*7))
        self.switches = [self.switch, self.weightedSwitch, self.lightSwitch, self.timedSwitch, self.lockedSwitch]

        # Enemies
        for i in range(4, 5):
            self.enemies.append(Slimer((16*i + 20, 26), direction = 1))

        for i in range(14, 15):
            self.enemies.append(Slimer((16*i - 20, 26), direction = 3))

        self.enemies += [
            Boner(vec(16*4, self.size[1] - 16 * 5), direction = 1),
            Boner(vec(16*4, self.size[1] - 16 * 10), direction = 1),

            Boner(vec(self.size[0] - 16 * 8, self.size[1] - 16 * 5), direction = 1),
            Boner(vec(self.size[0] - 16 * 8, self.size[1] - 16 * 10), direction = 1),

            Flapper(vec(16*6, self.size[1] - 16 * 10)),
            Flapper(vec(16*8, self.size[1] - 16 * 10)),
            Flapper(vec(16*12, self.size[1] - 16 * 10)),
            Flapper(vec(16*14, self.size[1] - 16 * 10)),


        ]
        # #Spawnable Objects
        self.chest = Chest(COORD[2][5], SPEECH["intro_chest"], ICON["plant"])
        self.sign = Sign((COORD[8][2]), SPEECH["intro_sign"])
        self.key = Key((COORD[4][5]))
        
        self.geemer2 = Geemer(((16*7)-3, (16*5)-4), SPEECH["intro_switches"], 1)
        self.geemer2.frame = 2
        self.geemer2.framesPerSecond = 8


        self.geemer3 = Geemer((self.lightSwitch.position[0]-2, self.lightSwitch.position[1]-2), SPEECH["intro_plantgeemer"], 2)
        self.geemer3.framesPerSecond = 6
        self.geemer4 = Geemer((COORD[2][8]), SPEECH["intro_pushableblocks"])
        self.npcs += [
                        self.geemer2, self.geemer3, self.geemer4,
                        Geemer((COORD[12][8]), SPEECH["intro_music"])
                        ]



        # Shift the x positions of everything in the room
        x_diff = 16*9 + 8 

        for i in self.npcs:
            i.position = vec(i.position[0] + x_diff, i.position[1])

        for i in self.switches:
            i.position = vec(i.position[0] + x_diff, i.position[1])

        for i in self.blocks:
            i.position = vec(i.position[0] + x_diff, i.position[1])

        for i in self.enemies:
            i.position = vec(i.position[0] + x_diff, i.position[1])


        # """
        # Display elements
        # """
        # #Background/room
        # self.walls = Walls("intro_1")
        # self.floor = Floor("intro_1")
        # self.effects = [
        #     Shadow("intro_1", alpha=50), Shadow("intro_1", "chest_light.png", alpha=50)
        # ]
        # self.effects_behind_walls = [
        #     Shadow(room_dir="intro_1", alpha=64, animate=True, nFrames=1)
        # ]
    
    def load_blocks(self):
        return

    def load_doors(self):
        return
        return super().load_doors()

    def trigger_collision(self, trigger_id):
        if trigger_id == 0:
            self.transport(Entrance, position=vec(16*9, 8), keepBGM=False)
        elif trigger_id == 1:
            self.transport(Intro_2, position=vec(16*9, 16*11), keepBGM=True)
    
    def load_progress(self):
        return

    def update_camera(self, seconds):
        ## == Get the targeted positions == #
        screen_width, screen_height = self.camera.getSize()
        center_target = (self.size[0] - screen_width) // 2
        center_target_left = center_target + (center_target // 2) + 32
        center_target_right = (center_target + screen_width) - (center_target // 2) - 16

        right_target = self.size[0] - screen_width
        player_center_x = self.player.getCenterX()

        # == Check where the player is == #
        # Top
        if self.player.position[1] <= (self.size[1] // 2) - 8:
            target_x = center_target
            target_y = 0
        
        # Left
        elif player_center_x < center_target_left:
                target_x = 0
                target_y = 304


        # Right
        elif player_center_x >= center_target_right:
            target_x = right_target
            target_y = 304


        # Center
        else:
            target_x = center_target
            target_y = 304

        blend = self.get_camera_blend(target_x, target_y, seconds, base_rate=5)
        self.camera.position[0] += (target_x - self.camera.position[0]) * blend
        self.camera.position[1] += (target_y - self.camera.position[1]) * blend

        # == Lock the camera in place == #
        if abs(target_x - self.camera.position[0]) < 0.5:
            self.camera.position[0] = target_x
        if abs(target_y - self.camera.position[1]) < 0.5:
            self.camera.position[1] = target_y

        Drawable.updateOffset(self.camera, self.size)
        
    

class Intro_1b(ChapelEngine):
    def __init__(self):

        """
        Initial conditions
        """
        super().__init__(
            room_dir = "intro_1",
            bgm="04",
            enemies=[],
            npcs = []
        )

        # self.itemsToCollect = 1
        # self.roomId = 1
        # #Music
        # self.bgm = "Furious_Anger.mp3"
        # #Puzzle conditions
        # self.enemyPlacement = 0
        # self.max_enemies = 2
        
        """
        Puzzle objects
        """
        #Blocks
        self.block = LockBlock((144,80))#Locked block
        self.block1 = Block((144,64),(5,4))#Middle disappearing block
        self.block2 = Block((128,64),(5,4))#Left
        self.block3 = Block((160,64),(5,4))#Right
        
        self.blockP = PushableBlock((16*6,16*8))#PushableBlock((96, 112))#Pushable Block
        
        self.rblock1 = Block((16*3, 16*5), (5,2))
        self.rblock2 = Block((16*5, 16*5), (5,2))
        self.rblock3 = Block((16*4, 16*6), (5,2))
        self.rblock4 = Block((16*11, 16*5), (5,2))
        self.rblock5 = Block((16*12, 16*6), (5,2))
        self.rblock6 = Block((16*14, 16*5), (5,2))
        self.rblock7 = Block((16*13, 16*6), (5,2))

        self.gblock1 = Block((16*8, 16*5), (5,3))
        self.gblock2 = Block((16*8, 16*6), (5,3))
        self.gblock3 = Block((16*9, 16*6), (5,3))
        self.gblock4 = Block((16*10, 16*6), (5,3))
        self.gblock5 = Block((16*10, 16*5), (5,3))
        
        self.yblock1 = Block((144,16*1), (5,5))
        self.yblock2 = Block((144-16,16*1), (5,5))
        self.yblock3 = Block((144+16,16*1), (5,5))

        self.blocks += [
            # self.block,
            # self.block1,
            # self.block2,
            # self.block3,

            self.blockP,

            self.rblock1,
            self.rblock2,
            self.rblock3,
            self.rblock4,
            self.rblock5,
            self.rblock6,
            self.rblock7,

            # self.gblock1,
            # self.gblock2,
            # self.gblock3,
            # self.gblock4,
            # self.gblock5,

            # self.yblock1,
            # self.yblock2,
            # self.yblock3
        ]

        self.trigger1 = Trigger(door = 0, id = 0)
        self.trigger2 = Trigger(door = 2, id = 1)
        # self.trigger2.position[1] -= 6
        self.blocks += [
            self.trigger1, self.trigger2
        ]
        
        self.doors = [0,2]
        # #add self.yblock1-3 back
        # self.blocks = [self.trigger1,  self.trigger2, 
        #                 self.block, self.block1, self.block2, self.block3,
        #                 #self.yblock1, self.yblock2, self.yblock3,
        #                 self.rblock1, self.rblock2, self.rblock3]

        # Switches
        self.weightedSwitch = WeightedSwitch((16*4,16*10))
        self.lockedSwitch = LockedSwitch(COORD[7][6])
        self.lightSwitch = LightSwitch(COORD[11][6])
        self.timedSwitch = TimedSwitch((16*14,16*10))
        self.switch = Switch((16*15,16*7))
        self.switches = [self.switch, self.weightedSwitch, self.lightSwitch, self.timedSwitch, self.lockedSwitch]

        # Enemies
        for i in range(4, 5):
            self.enemies.append(Slimer((16*i + 20, 26), direction = 1))

        for i in range(14, 15):
            self.enemies.append(Slimer((16*i - 20, 26), direction = 3))

        # #Spawnable Objects
        self.chest = Chest(COORD[2][5], SPEECH["intro_chest"], ICON["plant"])
        self.sign = Sign((COORD[8][2]), SPEECH["intro_sign"])
        self.key = Key((COORD[4][5]))
        
        self.geemer2 = Geemer(((16*7)-3, (16*5)-4), SPEECH["intro_switches"], 1)
        self.geemer2.frame = 2
        self.geemer2.framesPerSecond = 8


        self.geemer3 = Geemer((self.lightSwitch.position[0]-2, self.lightSwitch.position[1]-2), SPEECH["intro_plantgeemer"], 2)
        self.geemer3.framesPerSecond = 6
        self.geemer4 = Geemer((COORD[2][8]), SPEECH["intro_pushableblocks"])
        self.npcs += [
                        self.geemer2, self.geemer3, self.geemer4,
                        Geemer((COORD[12][8]), SPEECH["intro_music"])
                        ]
        

        # """
        # Display elements
        # """
        # #Background/room
        # self.walls = Walls("intro_1")
        # self.floor = Floor("intro_1")
        # self.effects = [
        #     Shadow("intro_1", alpha=50), Shadow("intro_1", "chest_light.png", alpha=50)
        # ]
        # self.effects_behind_walls = [
        #     Shadow(room_dir="intro_1", alpha=64, animate=True, nFrames=1)
        # ]
    
    def load_blocks(self):
        self.createLava()

    def load_doors(self):
        return super().load_doors()

    def trigger_collision(self, trigger_id):
        if trigger_id == 0:
            self.transport(Entrance, position=vec(16*9, 8), keepBGM=False)
        elif trigger_id == 1:
            self.transport(Intro_2, position=vec(16*9, 16*11), keepBGM=True)
    
    def load_progress(self):
        return




class Intro_2(ChapelEngine):
   
    def __init__(self):

        """
        Initial conditions
        """
        super().__init__(
                    room_dir = "intro_2",
                    bgm="04",
                    enemies=[
                        Boner(COORD[6][3]),
                        Boner(COORD[6][7]),
                        Boner(COORD[12][3]),
                        Boner(COORD[12][7]),
                    ],
                    npcs = [
                        Geemer(COORD[2][9], SPEECH["intro_combat"], fps = 32),
                        Geemer(COORD[12][2], SPEECH["skipping_text"], fps = 50)
                    ],
                    # room_name = "name.png"
        )
        
  
        self.trigger1 = Trigger(door = 0, id = 0)
        self.trigger2 = Trigger(door = 2, id = 2)
        self.trigger3 = Trigger(door = 3, id = 3)
        self.doors = [0,2,3]
        self.blocks += [
            self.trigger1, self.trigger2, self.trigger3
        ]
        # self.roomId = 2
        # self.ignoreClear = True
        
        #Puzzle conditions
        # self.resetting = True
        # self.enemyPlacement = 2
        # self.max_enemies = 4


    def trigger_collision(self, trigger_id):
        if trigger_id == 0:
            self.transport(Intro_1, position=vec(*get_exit_position(vec(RESOLUTION[0] * 2, RESOLUTION[1] * 2), 2)),
                           keepBGM=True)
        elif trigger_id == 1:
            return
        elif trigger_id == 2:
            self.transport(Intro_3, position=vec(*TRANSPORT_POSITIONS["bottom"]), keepBGM=True)




class Intro_3(ChapelEngine):
    def __init__(self):
        super().__init__(
            room_dir="intro_3",
            bgm="04",
            enemies = [
                Blamer(vec(16*9, 16*2), starting_frame = 100),
                # Blamer(vec(16*9, 16*7), starting_frame = 0),


                Slimer_Fast(vec(16*2, 16*4)),
                Slimer_Fast(vec(16*6, 16* 4)),
                Slimer_Fast(vec(16*10 + 8, 16*4)),

                # Slimer_Fast(vec(*COORD[12][2])),

            ]
        )

        # self.roomId = 3
        # self.ignoreClear = True
        # self.max_enemies = 0
        # self.enemyPlacement = 0
        # self.torches = []

        self.trigger1 = Trigger(door = 0, id = 0)
        self.trigger2 = Trigger(door = 2, id = 2)
        self.doors = [0,2]
        self.blocks += [
            self.trigger1, self.trigger2
        ]

        
    def trigger_collision(self, trigger_id):
        if trigger_id == 0:
            self.transport(Intro_2, vec(*TRANSPORT_POSITIONS["top"]), keepBGM=True)
        elif trigger_id == 2:
            self.transport(Intro_4, vec(*TRANSPORT_POSITIONS["bottom"]), keepBGM=True)





class Intro_4(ChapelEngine):
    def __init__(self):
        super().__init__(
            room_dir="intro_4",
            bgm="04",
            enemies = [
                # Dummy((COORD[8][5])), 
                # Dummy((COORD[9][5])), 
                # Dummy((COORD[10][5]))
            ]
        )

        # self.roomId = 3
        # self.ignoreClear = True
        # self.max_enemies = 0
        # self.enemyPlacement = 0
        # self.torches = []

        self.trigger1 = Trigger(door = 0, id = 0)
        self.trigger2 = Trigger(door = 2, id = 2)
        self.doors = [0,2]
        self.blocks += [
            self.trigger1, self.trigger2
        ]

        
    def trigger_collision(self, trigger_id):
        if trigger_id == 0:
            self.transport(Intro_3, vec(*TRANSPORT_POSITIONS["top"]), keepBGM=True)
        elif trigger_id == 2:
            self.transport(Grand_Chapel, vec(16*28,16*11), keepBGM=True)






class Grand_Chapel(ChapelEngine):
    def __init__(self):
        super().__init__(
            room_dir="grand_chapel",
            size=vec(912,208),
            bgm = "04"
        )

        # self.roomId = 4
        # self.bgm = "LA_SwordSearch.wav"
        # self.ignoreClear = True
        # self.max_enemies = 0
        # self.enemyPlacement = 0

        self.trigger1 = Trigger(door = 10, id = 1)
        self.trigger2 = Trigger(door = 13, id = 2)
        self.trigger3 = Trigger(door = 12, id = 3)
        self.trigger4 = Trigger(door = 11, id = 4)

        self.toLeft = Trigger(door = 1, id = "left")
        self.toRight = Trigger(door = 23, id = "right")

        self.toFlame = Trigger(door = 0, id = "flame")
        self.toIce = Trigger(door = 2, id = "ice")
        self.toThunder = Trigger(door = 20, id = "thunder")
        self.toGale = Trigger(door = 22, id = "gale")

        self.blocks += [
            self.trigger1, self.trigger2, self.trigger3, self.trigger4,

            self.toLeft,
            self.toFlame,
            self.toIce,
            self.toRight,
            self.toThunder,
            self.toGale
        ]
        # self.fire = Blessing(vec(16*7, 16*4), 0)
        # self.ice = Blessing(vec(16*11, 16*4), 1)
        # self.thunder = Blessing(vec(16*45, 16*4), 2)
        # self.wind = Blessing(vec(16*49, 16*4), 3)


        
        self.geemer = Geemer((16*9 - 4 + 304, 16*6), text = SPEECH["chapel_geemer"], color = 1)
        self.prompt = Geemer((16*11-4 + 304, 16*9), text = "Praise be to Majestus!")

        self.npcs = [
            self.geemer,
            self.prompt
        ]

        # self.spawning = [self.ice,
        #                     self.fire,
        #                     self.thunder,
        #                     self.wind,
        #                     self.geemer,
        #                     self.prompt
        #                     ]

        self.doors = [0,2]
    
    # def handlePrompt(self):
    #     if self.promptResult:
    #         if self.selectedItem == 0:
    #             if INV["flameShard"] >= INV["flameCost"]:
    #                 INV["flameShard"] -= INV["flameCost"]
    #                 if INV["flameCost"] == 1:
    #                     INV["flameCost"] = 5
    #                     self.fire.updateCost()
    #                 self.displayText("Flames upgraded!")
    #             else:
    #                 self.displayText("Not enough shards.")
    #             self.promptResult = False

    #         elif self.selectedItem == 1:
    #             if INV["frostShard"] >= INV["frostCost"]:
    #                 INV["frostShard"] -= INV["frostCost"]
    #                 if INV["frostCost"] == 1:
    #                     INV["frostCost"] = 5
    #                     self.fire.updateCost()
    #                 self.displayText("Ice upgraded!")
    #             else:
    #                 self.displayText("Not enough shards.")
    #             self.promptResult = False

    #         elif self.selectedItem == 2:
    #             if INV["boltShard"] >= INV["boltCost"]:
    #                 INV["boltShard"] -= INV["boltCost"]
    #                 if INV["boltCost"] == 1:
    #                     INV["boltCost"] = 5
    #                     self.fire.updateCost()
    #                 self.displayText("Bolt upgraded!")
    #             else:
    #                 self.displayText("Not enough shards.")
    #             self.promptResult = False

    #         if self.selectedItem == 3:
    #             if INV["galeShard"] >= INV["galeCost"]:
    #                 INV["galeShard"] -= INV["galeCost"]
    #                 if INV["galeCost"] == 1:
    #                     INV["galeCost"] = 5
    #                     self.fire.updateCost()
    #                 self.displayText("Gale upgraded!")
    #             else:
    #                 self.displayText("Not enough shards.")
    #             self.promptResult = False

        

    # def on_enter(self):
    #     self.fire.updateCost()

    #override
    # def createBlocks(self):
    #     return

    # def setDoors(self):
    #     return
    
    # def createBounds(self):
    #     """
    #     Creates boundaries on the outer edge of the map
    #     """
    #     return
    #     #Left side
    #     for i in range(1, 5):
    #         self.blocks.append(IBlock((8,i*16)))
    #     for i in range(8, 12):
    #         self.blocks.append(IBlock((8,i*16)))
    #     #Right side
    #     for i in range(1, 5):
    #         self.blocks.append(IBlock((912-24,i*16)))
    #     for i in range(8, 12):
    #         self.blocks.append(IBlock((912-24,i*16)))
    #     #Top side
    #     for i in range(1,8):
    #         self.blocks.append(IBlock((i*16, 0)))
    #     for i in range(11, 18):
    #         self.blocks.append(IBlock((i*16, 0)))
    #     #Bottom side
    #     for i in range(1,8):
    #         self.blocks.append(IBlock((i*16, RESOLUTION[1]-16)))
    #     for i in range(11, 18):
    #         self.blocks.append(IBlock((i*16, RESOLUTION[1]-16)))
        

    # #override
    # def blockCollision(self):
    #     for b in self.blocks:
    #         self.projectilesOnBlocks(b)
    #         if self.player.doesCollide(b):
    #             if b == self.trigger1:
    #                 self.transport(Intro_3, 2)
    #             else:
    #                 self.player.handleCollision(b)


    def load_blocks(self):
        return
    
    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Intro_4, vec(*TRANSPORT_POSITIONS["top"]), keepBGM=True)
        elif trigger_id == "flame":
            self.transport(fields.Flame_0, vec(*TRANSPORT_POSITIONS["top"]), keepBGM=False)
        elif trigger_id == "thunder":
                    self.transport(throwdown.Thunder_1, vec(*TRANSPORT_POSITIONS["top"]), keepBGM=False)
        elif trigger_id == "ice":
            self.transport(isles.Ice_1, vec(*TRANSPORT_POSITIONS["bottom"]), keepBGM=False)
    