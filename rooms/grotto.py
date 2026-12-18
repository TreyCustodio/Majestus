from gameObjects import *

from . import chapel

"""
Map Data for Wavering Grotto

~Your hopes and dreams sink into the moist sand beneath your feet...~
~But your mind and heart force them back to the surface...~
"""

class Template(MajestusEngine):
    """(WIP) Template for constructing new rooms"""
    def __init__(self):
        super().__init__(enemies= [],
                         bgm = "03", room_dir = "tut_1",
                         roomId=0)
        self.trigger1 = None
        self.doors = []

    def load_blocks(self):
        return

    def trigger_collision(self, trigger_id):
        return

    def load_progress(self):
        return

    def load_doors(self):
        return









    
class Wavering_1(MajestusEngine):
    """New version of the first room"""
    def __init__(self):
        super().__init__(enemies = [
                                    # Fire_Flapper(vec(16*10, 16*4)),
                                    # Ice_Flapper(vec(16*8, 16*2)),
                                    # BetaFlapper(vec(16*9, 16*3)),
                                    # Gale_Flapper(vec(16*8, 16*4)),
                                    # Thunder_Flapper(vec(16*10, 16*2)),


                                    # Ice_Boner(vec(16*14, 16*4)),
                                    # Boner(vec(16*13, 16*5)),
                                    # Ice_Boner(vec(16*12, 16*4)),
                                    # Fire_Boner(vec(16*14, 16*6)),
                                    # Boner(vec(16*9, 16*5)),
                                    # Fire_Boner(vec(16*12, 16*6)),

                                    # Stinger(vec(16*3, 16*6)),
                                    ],
                         npcs = [
                            #  Geemer(vec(16*3, 16*3), text = SPEECH["wavering_geemer1"])
                         ],

                         bgm="03",
                         room_dir="tut_1",
                         roomId=4
                        )

        self.trigger1 = Trigger(door = 2, id=1)
        self.doors = [2]

    def load_blocks(self):
        self.blocks.append(self.trigger1)
        self.createSquare()

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_2, position=vec(16*28, 16*11), keepBGM=True)

    def load_progress(self):
        return
    
    def load_doors(self):
        self.set_doors("square")










class Wavering_2(MajestusEngine):
    """New version of the first room"""
    def __init__(self):
        super().__init__(size = vec(608, 208),
                         enemies = [
                                    # Slimer_Poison(vec(16*7, 16*5 + 8)),
                                    # Slimer_Poison(vec(16*21, 16*5 + 8)),
                                    # Slimer_Fast(vec(16*14, 16*5 + 8)),

                                    Slimer(vec(16*7, 16*5 + 8)),
                                    Slimer(vec(16*21, 16*5 + 8)),
                                    Slimer(vec(16*14, 16*5 + 8)),

                                    
                                    ],
                         

                         bgm="03", room_dir="tut_2",
                         roomId=5
                        )
        self.npcs = [
            Sign(vec(self.size[0] - (64*2), 16 * 5), text= SPEECH["tutorial_1"], icon = (7,0)),
            Sign(vec(16*4, 16 * 5), text= SPEECH["tutorial_1b"], icon = (7,0))

            ]
        
        self.triggers = [
            Trigger(vec(16*27,208-2), width=48, id=1),
            Trigger(vec(16*8,-14), width=48, id=2),
            Trigger(vec(16*27, -14), width = 48, id=3),
            # Trigger(door = 6, width = 48, id=4),
        ]

        self.doors = [
                      1,2,
                      4,6,7
                      ]

    def load_enemies(self):
        super().load_enemies()

        if self.player.position[0] > 304:
            self.loaded_enemies += [
                # Boner(vec(16*8, 16*3)),
                Boner(vec(16*9, 16*3)),
                # Boner(vec(16*10, 16*3))
            ]
        else:
            self.loaded_enemies += [
                Boner(vec(16*8 + 304, 16*3)),
                # Boner(vec(16*9 + 304, 16*3)),
                # Boner(vec(16*10 + 304, 16*3))
            ]
            
    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createHorizontal()

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_1, position_int=2, keepBGM=True)
        elif trigger_id == 2:
            self.transport(Wavering_3, vec(16*9, 16*18), keepBGM=True)
        elif trigger_id == 3:
            self.transport(Wavering_Shop, position_int=0, keepBGM=True)
        elif trigger_id == 4:
            self.transport(Wavering_Farm, position_int=3, keepBGM=True)

    def load_progress(self):
        return
    
    def load_doors(self):
        self.set_doors("square", 2)

    def update_camera(self, seconds):
        ## == Get the targeted positions == #
        screen_width, screen_height = self.camera.getSize()
        center_target = (self.size[0] - screen_width) // 2
        center_target_left = center_target + (center_target // 2) + 48
        center_target_right = (center_target + screen_width) - (center_target // 2) - 16

        right_target = self.size[0] - screen_width
        player_center_x = self.player.getCenterX()

        # == Check where the player is == #
        # Left
        if player_center_x < center_target_left:
                target_x = 0

        # Right
        elif player_center_x >= center_target_right:
            target_x = right_target

        # Center
        else:
            target_x = center_target
        target_y = 0

        blend = self.get_camera_blend(target_x, target_y, seconds, base_rate=4)
        self.camera.position[0] += (target_x - self.camera.position[0]) * blend
        self.camera.position[1] += (target_y - self.camera.position[1]) * blend

        # == Lock the camera in place == #
        if abs(target_x - self.camera.position[0]) < 0.5:
            self.camera.position[0] = target_x
        if abs(target_y - self.camera.position[1]) < 0.5:
            self.camera.position[1] = target_y

        Drawable.updateOffset(self.camera, self.size)












class Wavering_Farm(MajestusEngine):
    """New version of the first room"""
    def __init__(self):
        super().__init__(enemies = [Slimer(vec(16*7, 16*5 + 8)),
                                    Slimer(vec(16*21, 16*5 + 8)),
                                    Slimer(vec(16*14, 16*5 + 8)),
                                    ],
                         bgm="03", room_dir="tut_1",
                         roomId=5
                        )
        
        self.triggers = [
            Trigger(door = 3, width=48, id=1),
        ]
        self.doors = [
                      3
                      ]

    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createSquare()

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_2, position_int=3, keepBGM=True)

    def load_progress(self):
        return
    
    def load_doors(self):
        self.set_doors("square")
















class Wavering_Shop(MajestusEngine):
    """New version of the first room"""
    def __init__(self):
        super().__init__(
                         enemies = [],
                         npcs = [
                             DarkCloak(vec(144, 48))
                         ],
                        #  bgm="15",
                         bgm="03",

                         room_dir="tut_shop",
                         roomId=6,

                         shop_items= [
                            Beer(vec(16*4, 16*4), display=True),
                            Potion(vec(16*7, 16*4), display=True),
                            Smoothie(vec(16*11, 16*4), display= True),
                            ChanceEmblem(vec(16*14, 16*4), display = True),
                         ]
                        )

        self.doors = [0]
        self.triggers = [
            Trigger(vec(16*8,206), width=48, id=1),
        ]

    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.create_shop()
        for i in range(3,10):
            self.blocks.append(IBlock(vec(16*i, 16*4)))
            self.blocks.append(IBlock(vec(16*i + (16*7), 16*4)))

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_2, vec(16*28, 16), keepBGM=True)

    def load_progress(self):
        return
    
    def load_doors(self):
        self.set_doors("square")














class Wavering_3(MajestusEngine):
    """New version of the first room"""
    def __init__(self):
        super().__init__(size = vec(304, 320),
                         enemies = [Boner(vec(16*8, 16*5 + 8)),
                                    Boner(vec(16*9, 16*5 + 8)),
                                    Boner(vec(16*10, 16*5 + 8)),

                                    Gleemer(vec(16*3, 16*13)),
                                    Gleemer(vec(16*3, 16*11 - 8)),
                                    Gleemer(vec(16*3, 16*8)),
                                    ],

                         npcs = [
                                Sign(vec(16*9, 16*15), text= SPEECH["tutorial_2"], icon = (7,0))
                                ],

                         bgm="03", room_dir="tut_3",
                         roomId=7,

                        )

        self.doors = [0,2,1]
        self.blocks += [
            # Sign collision
            IBlock(vec(16*9, 16*15)),
            
        ]
        
        self.triggers = [
            Trigger(vec(16*8, self.size[1]-2), width=48, id = 1),
            Trigger(vec(16*8, -14), width=48, id = 2),
            Trigger(vec(16*18 + 14, 16*5), height=48, id = 3)
        ]

    def unlock_door(self, door):
        super().unlock_door(door)
        FLAGS[12] = True
    
    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createVertical()

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_2, position_int=2, keepBGM=True)
        elif trigger_id == 2:
            # self.transport(Wavering_Boss, vec(16*9,16*9), keepBGM=False)
            # self.transport(chapel.Entrance, vec(*get_exit_position(vec(RESOLUTION[0], RESOLUTION[1] * 2), 0)), keepBGM=False)
            self.transport(Wavering_5, vec(16 * 9 + 304, 16*9), keepBGM=False)


        elif trigger_id == 3:
            self.transport(Wavering_4, position_int=3, keepBGM=True)

    def load_progress(self):
        if not FLAGS[12]:
            self.blocks += [Lock(vec(16*8, 0), "tut_3")]
        return
    
    def load_doors(self):
        self.set_doors("vertical")















class Wavering_4(MajestusEngine):
    """New version of the first room"""
    def __init__(self):
        super().__init__(enemies = [Flapper(vec(16*8, 16*5)),
                                    Flapper(vec(16*8, 16*7)),

                                    Flapper(vec(16*9, 16*6)),

                                    Flapper(vec(16*10, 16*5)),
                                    Flapper(vec(16*10, 16*7))
                                    ],
                         npcs = [
                             Sign(vec(16*4, 16*3), text=SPEECH["tutorial_3"])
                         ],
                         bgm="03", room_dir="tut_4",
                         roomId=8,

                         has_reward=True,
                         reward = Key(vec(16*9, 16*6), is_reward=True)
                        )

        self.doors = [3]
        self.triggers = [
            Trigger(vec(-14, 16*5), height=48, id = 1)
        ]

    def collect_reward(self):
        FLAGS[11] = True

    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createSquare()

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_3, vec(16*17, 16*6), keepBGM=True)

    def load_progress(self):
        if FLAGS[11]:
            self.has_reward = False
        return
    
    def load_doors(self):
        self.set_doors("square")

















class Wavering_Boss(MajestusEngine):
    """Example Boss Room"""
    def __init__(self):
        super().__init__(enemies = [
                                    # Ice_Boner(vec(16*8, 16*4)),
                                    # Boner(vec(16*9, 16*4)),
                                    # Ice_Boner(vec(16*10, 16*4))
                                    ],
                         bgm="09",
                         room_dir="alpha_flapper",
                         roomId=4
                        )

        self.trigger1 = Trigger(door = 0, id=1)
        self.trigger2 = Trigger(door = 2, id=2)

        self.doors = [0]
        self.boss = IceAlphaFlapper(vec(16*8, 16*4))

        self.text_int = 0

    def load_blocks(self):
        self.blocks += [self.trigger1, self.trigger2]
        self.createSquare()

    def trigger_collision(self, trigger_id):
        if self.fighting_boss:
            self.player.handleCollision(self.trigger1)
            return
        
        if trigger_id == 1:
            self.transport(Wavering_3, position=vec(140, 20), keepBGM=False)

        elif trigger_id == 2:
            self.transport(chapel.Entrance, vec(*get_exit_position(vec(RESOLUTION[0], RESOLUTION[1] * 2), 0)), keepBGM=False)


    def load_progress(self):
        return
    
    def load_doors(self):
        self.set_doors("square")

    def update(self, seconds, update_enemies=True, update_weapons=True):
        super().update(seconds, update_enemies, update_weapons)

        if self.text_int == 0:
            if self.player.position[1] <= 16*6:
                self.display_text(SPEECH["alpha_flapper1"])
                self.text_int = 1
                SoundManager.getInstance().fadeout_bgm()
                return

        elif self.text_int == 1:
            if not self.speaking:
                self.bsl("19")
                self.text_int = 2

        elif self.text_int == 2:
            if self.boss.dead:
                self.display_text(SPEECH["alpha_flapper2"])
                self.text_int = 3

        elif self.text_int == 3:
            if self.speaking == False:
                FLAGS[110] = True
                self.player.keyUnlock()
                self.text_int = 4




class Wavering_5(MajestusEngine):
    """Stinger room"""
    def __init__(self):
        super().__init__(size = vec(608, 208),
                         enemies = [
                                    ],
                         npcs = [
                         ],
                         bgm="03", room_dir="tut_2",
                         roomId=8,

                        #  has_reward=True,
                        #  reward = Key(vec(16*9, 16*6), is_reward=True)
                        )

        self.doors = [1,2,
                      4,6,7]
        self.triggers = [
            Trigger(vec(-14, 16*5), height=48, id = 1)
        ]

    def collect_reward(self):
        return
        # FLAGS[11] = Trues

    def load_blocks(self):
        self.blocks = self.triggers + self.blocks
        self.createSquare()
        self.create_pool(vec(16*6, 16*6), width=16)

    def trigger_collision(self, trigger_id):
        if trigger_id == 1:
            self.transport(Wavering_3, vec(16*17, 16*6), keepBGM=True)

    def load_progress(self):
        return
    
    def load_doors(self):
        self.set_doors("square", 2)