from . import Drawable, Animated, QuestIcon, IconManager, InteractIcon, HudManager
from utils import SpriteManager, SCALE, RESOLUTION, vec, rectAdd, SoundManager, SPEECH, ICON, INV, FLAGS
import pygame

from random import randint


class Interactable(Animated):
    """
    Interactable objects with an additional collision rect for interaction w/ player
    """

    def __init__(self, position = vec(0,0), fileName="", offset=None, mobster = False, nFrames = 6, fps = 8, icon = None):
        super().__init__(position, fileName, offset,
                         nFrames = nFrames, fps = fps)
        self.nFrames = nFrames
        self.fps = fps
        self.interacted = False
        self.animate = False
        self.interactable = False
        self.interact_icon = InteractIcon((self.position[0],self.position[1]-16))
        self.drop = False
        self.disappear = False
        self.id = ""
        self.ignore_collision = False
        self.mobster = mobster
        self.icon = icon
        self.text = ""

    def update_icon_pos(self):
        self.interact_icon.position = (self.position[0], self.position[1] - 16)

    def get_text(self):
        return self.text

    def get_char_sound(self):
        return "text_2.wav"
    
    def get_icon(self):
        return self.icon
    
    def get_interaction_rect(self):
        oldRect = self.getCollisionRect()
        newRect = pygame.Rect((oldRect.bottomleft),(oldRect.width,5))
        return newRect

    def draw_icon(self, drawSurface):
        if self.interactable:
            self.update_icon_pos()
            self.interact_icon.draw(drawSurface)

    def draw(self, drawSurface, drawHitbox = False, draw_icon = True):
        super().draw(drawSurface, drawHitbox)
        if drawHitbox:
            interaction = rectAdd(-Drawable.CAMERA_OFFSET, self.get_interaction_rect())
            pygame.draw.rect(drawSurface, (255,255,255), interaction, 1)

        if draw_icon:
            self.draw_icon(drawSurface)

    def interact(self):
        pass

    def start_mobster(self):
        return
        engine.displayText("Y/NWant to battle?")
        engine.selectedItem = "mobster"

    def set_interactable(self):
        """Set self.interactable to True"""
        self.interactable = True

    def update(self, seconds):
        super().update(seconds)
        if self.interactable:
            IconManager.update(self.interact_icon, seconds)


class ShopKeep(Interactable):
    """Shop keeper class"""
    def __init__(self, position = vec(0,0), file_name = "npc_boner.png", offset = (0,0),
                 text = SPEECH["null"], icon = None,
                 nFrames = 6):
            
        super().__init__(position, file_name, (0,0), nFrames=nFrames)
        self.text = text
        self.animate = True
        self.icon = icon
        self.id = "shop"


    def get_text(self):
        return self.text
    
    def interact(self):
        """Trigger the shop routine"""
        self.interacted = True
        # engine.displayText(self.text, self.icon)

    def get_exit_text(self):
        """The text that is displayed when the player quits shopping"""
        return "Thank you for your business, man.\n"
    
class DarkCloak(ShopKeep):
    """Shop keeper for Wavering Grotto 1"""
    def __init__(self, position = vec(0,0),
                 text = SPEECH["wavering_shop_1"]):
        
        super().__init__(position, "npc_boner.png", (0,0), nFrames=6,
                         text=text, icon=(0,1))

    def get_text(self):
        if not FLAGS[10]: FLAGS[10] = True 
        if FLAGS[10]:
            r = randint(1,2)
            if r == 1:
                return SPEECH["wavering_shop_1"]
            elif r == 2:
                return SPEECH["wavering_shop_2"]

        return super().get_text()
    
    def get_char_sound(self):
        return "skeleton_1.wav"
    
    def update_icon_pos(self):
        self.interact_icon.position = (self.position[0] + 1, self.position[1] - 16)

class Chest(Interactable):
    """
    Your typical chest. Remains
    opened once opened.
    """
    def __init__(self, position = vec(0,0), text = SPEECH["null"], icon = None):
        super().__init__(position, "Objects.png", (0,1))
        self.icon = icon
        #self.interact_icon = QuestIcon((self.position[0], self.position[1] -16))
        self.text = text

    def interact(self, engine):#drawSurface
        if self.interacted:
            engine.displayText("Empty.", large = False)

        else:
            self.interacted = True
            self.image = SpriteManager.getInstance().getSprite("Objects.png", (1,1))
            SoundManager.getInstance().playSFX("click1.wav")
            SoundManager.getInstance().playSFX("click2.wav")
            if self.icon != None:
                engine.displayText(self.text, self.icon)
                ##Plant
                if self.icon == ICON["plant"]:
                    INV["plant"] += 1
                ##Bombofauns
                elif self.icon == ICON["bombo"]:
                    if INV["hasBombo"] == False:
                        INV["hasBombo"] = True
                        return
                    else:
                        INV["maxBombo"] += 5
                        INV["bombo"] = INV["maxBombo"]
            else:
                engine.displayText(self.text)


class Sign(Interactable):
    def __init__(self, position = vec(0,0), text = SPEECH["null"], icon = None):
        super().__init__(position, "Objects.png", (1,2))
        self.text = text
        self.icon = icon

    
class Grave(Interactable):
    def __init__(self, position = vec(0,0), text = SPEECH["null"]):
        super().__init__(position, "Objects.png", (7,0))
        self.text = text
    
    def interact(self, engine):
        engine.displayText(self.text)

class NpcBopper(Interactable):
    def __init__(self, position = vec(0,0), text = SPEECH["null"]):
        super().__init__(position, "npcBopper.png", (0,0))
        self.animate = True
        self.nFrames = 8
        self.framesPerSecond = 12
        self.text = text
    
    def interact(self, engine):
        engine.displayText(self.text)

    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 20))

class Barrier(Interactable):
    def __init__(self, position = vec(0,0), element = 0):
        super().__init__(position, "barrier.png", (0,element))
        if element == 0:
            self.text = SPEECH["ice"]
        elif element == 1:
            self.text = SPEECH["fire"]
            self.framesPerSecond = 8
            self.row = 1
        elif element == 2:
            self.text = SPEECH["thunder"]
            self.framesPerSecond = 40
            self.row = 2
        else:
            self.text = SPEECH["wind"]
            self.row = 3


    def interact(self,engine):
        engine.displayText(self.text)

class Blessing(Interactable):
    def __init__(self, position = vec(0,0), element=0):
        #0 -> ice
        #1 -> fire
        #2 -> thunder
        #3 -> wind
        super().__init__(position, "blessing.png", (0,element))
        if element == 1:
            self.cost = INV["frostCost"]
            self.text = "Y/NUpgrade ice for "+str(self.cost)+ " shards?"
            self.row = 1
        elif element == 0:
            self.cost = INV["flameCost"]
            self.text = "Y/NUpgrade flames for "+str(self.cost)+ " shards?"
            self.framesPerSecond = 8
            self.row = 0
        elif element == 2:
            self.cost = INV["boltCost"]
            self.text = "Y/NUpgrade bolt for "+str(self.cost)+ " shards?"
            self.framesPerSecond = 20
            self.row = 2

        else:
            self.cost = INV["galeCost"]
            self.text = "Y/NUpgrade wind for "+str(self.cost)+ " shards?"
            self.row = 3

        self.animate = True
        self.nFrames = 4
        self.element = element


    def updateCost(self):
        if self.element == 0:
            self.cost = INV["flameCost"]
            self.text = "Y/NUpgrade fire for "+str(self.cost)+ " shards?"
        elif self.element == 1:
            self.cost = INV["frostCost"]
            self.text = "Y/NUpgrade ice for "+str(self.cost)+ " shards?"
        elif self.element == 2:
            self.cost = INV["boltCost"]
            self.text = "Y/NUpgrade thunder for "+str(self.cost)+ " shards?"
        elif self.element == 3:
            self.cost = INV["galeCost"]
            self.text = "Y/NUpgrade wind for "+str(self.cost)+ " shards?"
    
    def getCollisionRect(self):
        return super().getCollisionRect()
    
    def interact(self, engine):
        engine.selectedItem = self.element
        engine.displayText(self.text)

class Mage(Interactable):
    def __init__(self, position = vec(0,0), text = SPEECH["null"], fps = 1):
        super().__init__(position, "mage.png", (0,0))
        self.animate = True
        self.framesPerSecond = fps
        self.nFrames = 2
        self.text = text
    
    def getCollisionRect(self):
        return pygame.Rect((self.position[0]+2, self.position[1]+5), (13,15))
    
    def interact(self, engine):
        engine.displayText(self.text)
    
    def update(self, seconds):
        super().update(seconds)

class Geemer(Interactable):
    def __init__(self, position = vec(0,0), text = SPEECH["null"], variant = None, maxCount = 0, fps = 16, color = 0, hungry = False, feedText = "", mobster = False):
        super().__init__(position, "geemer.png", (0, color), mobster=mobster, icon = ICON["geemer"+str(color)])
        self.interact_icon.position = (self.position[0]+3, self.position[1]-16)
        self.vel = vec(0,0)
        self.position = position
        self.text = text
        self.row = color
        self.nFrames = 6
        self.animate = True
        self.framesPerSecond = fps
        self.hungry = hungry
        self.feedText = feedText
        self.fead = not hungry
        
        self.ignore_collision = False
        self.max = maxCount
        self.variant = variant #Repeats same line of text over and over
        self.dialogueCounter = 0 #Helpful for displaying multiple different conversations

    def get_text(self):
        return self.text
    
    def get_icon(self):
        return self.icon

    def get_char_sound(self):
        return "geemer_1.wav"
    
    def update_icon_pos(self):
        self.interact_icon.position = (self.position[0]+3, self.position[1] - 16)

    def getCollisionRect(self):
        return pygame.Rect((self.position[0]+3, self.position[1]+2),(16,16))
    
    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-1,self.position[1]+9), (24,11))
    
    def set_text(self, text=""):
        """
        For when characters display different dialogue after interaction
        """
        if text != "":
            self.text = text
        elif (self.interacted and (self.variant != None)):
            
            if self.dialogueCounter > self.max:
                self.dialogueCounter = 0

            if self.dialogueCounter == 0:
                if self.variant == 0:
                    self.text = SPEECH["intro_geemer1"]
                elif self.variant == 1:
                    self.text = SPEECH["intro_switches2"]
                elif self.variant == 2:
                    self.text = SPEECH["intro_plantgeemer3"]
                return
            
            elif self.dialogueCounter == 1:
                if self.variant == 0:
                    self.text = SPEECH["intro_geemer2"]

            elif self.dialogueCounter == 2:
                if self.variant == 0:
                    self.text = SPEECH["intro_geemer3"]
                return
            
    def interact(self):
        return
    # def interact(self, engine):
    #     if self.variant == "dispo":
    #         if INV["plant"] >= 1:
    #             self.text = SPEECH["flame_roll"]
    #         else:
    #             self.text = SPEECH["flame_dispo"]

    #         engine.displayText(self.text, self.icon)
    #         engine.selectedItem = "roll"
    #         return
        
    #     if not self.interacted:
    #         #Display based on variant and inventory
    #         if self.variant == 2:
    #             if INV["plant"] >= 1:
    #                 self.interacted = True
    #                 self.text = SPEECH["intro_plantgeemer2"]
    #                 INV["plant"] -= 1
    #                 self.ignore_collision = True
    #                 self.framesPerSecond = 2
    #                 self.vel = vec(10, 0)
    #             else:
    #                 engine.displayText(self.text, self.icon)
    #                 return

    #         elif self.variant == 0 and not INV["shoot"]:
    #             INV["shoot"] = True
    #             self.interacted = True

    #         else:
    #             self.interacted = True
    #     elif self.hungry and INV["plant"] >= 1:
    #         engine.displayText(self.feedText)
    #         self.fead = True
    #         self.ignore_collision = True
    #         self.framesPerSecond = 5
    #         self.vel = vec(10, 0)
    #         INV["plant"] -= 1
    #         self.text = self.feedText
    #         return
        
    #     elif (self.variant != None):
    #         self.set_text()
    #         self.dialogueCounter += 1

    #     engine.displayText(self.text, self.icon)
       
    
    def update(self, seconds):
        super().update(seconds)
        self.position += self.vel * seconds



class Jeemer_Entrance(Geemer):
    def __init__(self, position=vec(0, 0), text=SPEECH["entrance_geemer_1"]):
        super().__init__(position, text)
        self.dialogue_int = 0

    def get_text(self):
        if self.dialogue_int == 0:
            self.dialogue_int += 1
            return SPEECH["entrance_geemer_1"]
        elif self.dialogue_int == 1:
            self.dialogue_int += 1
            return SPEECH["entrance_geemer_2"]
        elif self.dialogue_int == 2:
            self.dialogue_int += 1
            return SPEECH["entrance_geemer_3"]
        elif self.dialogue_int == 3:
            return SPEECH["entrance_geemer_4"]


"""
Pickups/replenishables
- instant recharge on thunderclap
- fill up wind meter
- health
- temporary infinite recharge
"""
class GreenHeart(Interactable):
    def __init__(self, position = vec(0,0)):
        super().__init__(position, "drops.png", (0,5))
        self.animate = True
        self.row = 5
        self.nFrames = 4
        self.framesPerSecond = 8
        self.id = "greenHeart"
        self.ignore_collision = True

    def getCollisionRect(self):
        return pygame.Rect((self.position[0], self.position[1]+1), (16,14))
    
    def draw(self, drawSurface, drawHitbox = False, draw_icon = True):
        Interactable.draw(self, drawSurface, drawHitbox, draw_icon)

    def get_interaction_rect(self):
        oldRect = self.getCollisionRect()
        newRect = pygame.Rect((oldRect.bottomleft),(oldRect.width,5))
        return pygame.Rect((self.position[0]-2, self.position[1]-2), (20,20))
    
    def interact(self, engine):
        if not self.interacted:
            SoundManager.getInstance().playSFX("solve.wav")
            self.interacted = True
            INV["max_hp"] += 1
            engine.healPlayer(INV["max_hp"])
            if not FLAGS[5]:
                FLAGS[5] = True
                engine.displayText("This is an [Emerald Heart]!&&\nYour maximum HP will go\n    up by 1 point!\nEach boss in Majestus will\ndrop a heart upon defeat.\nCan you defeat them all?&&\n")
            else:
                engine.displayText("Got an Emerald Heart!&&\n  Your maximum HP has\n   increased by 1!\n")
            engine.disappear(self)

    
class ShopItem(Interactable):
    def __init__(self, position=vec(0, 0), fileName="",
                 offset=None, animate = False, row = 0, nFrames=6,
                 fps=4, display = False):
        super().__init__(position, fileName, offset, nFrames=nFrames, fps=fps)
        self.display = display
        self.animate = animate
        self.row = row

    def get_buy_text(self):
        return "Placeholder\n"

    def get_info_text(self):
        return "Placeholder\n"
    
    def interact(self, buy = False, info = False) -> str:
        if buy:
            return self.get_buy_text()
        elif info:
            return self.get_info_text()

class Beer(ShopItem):
    """
    Beer in the shop
    """
    def __init__(self, position=vec(0,0), display = False):
        super().__init__(position, "shop_items.png", (0,2), animate=True,
                         nFrames=4, display=display,
                         row=2)

    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 20))

    def get_info_text(self):
        return "That's a drink brewed locally in\n%rScorching Fields% .$$\nYou'll move slower, but you'll feel\na whole lot stronger.$$\nThing is, you need an %rID%  \nto buy it...\n"

    def get_buy_text(self):
        if not INV["id"]:
            return "A %ybeer% ?&&\nMay I see your %rID%  please?$$\n..................$$\nSorry, but I can't sell you a drink\nif you don't have an %rID% .\n"
    
class Potion(ShopItem):
    """
    Potion in the shop
    """
    def __init__(self, position=vec(0,0), display = False):
        super().__init__(position, "shop_items.png", (0,0), animate=True,
                         nFrames=4, display=display)

    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 20))

    def get_info_text(self):
        return "That's %rJeemer Juice% .&&\nDrinking a serving of this bestows\nyou a bit of health.$$\nSmells a lot like cherries.$$\n\nWashington would be proud.\n"
    
    def get_buy_text(self):
        if INV["potion"] >= 9:
            return "Dang, how many of those\ndo you need, man?$$\nSorry, but I'm gonna save some\nfor someone who actually has\nroom in their pockets.\n"
        
        return "Y/NEverybody loves these, man.$$\nIt's only %g10 bucks%  for\none %rJeemer Juice% .\n"

    def buy(self):
        if INV["money"] < 10:
            return "Nope, not enough %gbucks% .\n"

        INV["money"] -= 10
        INV["potion"] += 1

        return "You bought some %rJeemer Juice% !&&\nDrink it from the [ITM]\nrow in the pause menu!\n"
    
    # def interact(self):
    #     return
    #     ##Displays in the shop
    #     if self.display:
    #         engine.displayText("A small potion.&&\nSmells like cherries.\nWashington would be proud.\n")
    #         return
        
    #     if INV["money"] < 5:
    #         engine.displayText("Not enough cash...&&\n")
    #     elif INV["potion"] <= 8:
    #         engine.displayText("Y/NSmall potion for 5 bucks?")
    #         engine.selectedItem = "potion"
        
    #     else:
    #         engine.displayText("Sorry, but you can't carry\nany more of those.\n")

class Smoothie(ShopItem):
    """
    Delectable Smoothie!
    """
    def __init__(self, position=vec(0,0), display = False):
        super().__init__(position, "shop_items.png", (0,1), animate=True,
                         row=1, nFrames=4, display=display)
    
    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 18))

    def get_info_text(self):
        return "That's a %bdelectable smoothie%~!\n(trademarked, of course).$$\nIt's straw lickin' good,\nand it'll make you feel\nfive points healthier!\n"

    def get_buy_text(self):
        if INV["smoothie"] >= 9:
            return "Hey, you shouldn't go carrying\ntoo many of these!$$\nThey could end up going bad!\n"
        
        return "Y/NFor a %bdelectable smoothie%~\nit'll be %g20 bucks%~.\n"
    
    def buy(self) -> str:
        if INV["money"] < 20:
            return "Sorry, but you don't have\nenough %gbucks%~, bud.\n"
        
        INV["money"] -= 20
        INV["smoothie"] += 1

        return "Sweet! A %bdelectable smoothie%~!$$\nDrink it from the [ITM]\nrow in the pause menu!$$\nMmmmm! Delicioso!\n"
    
    # def interact(self, engine):
    #     if self.display:
    #         engine.displayText("A delectable smoothie!\nStraw lickin' good!\n")
    #         return
    #     if INV["money"] < 20:
    #         engine.displayText("A smoothie! Don't you\nwish you had 20 bucks?\n")
    #     elif INV["smoothie"] <= 8:
    #         engine.displayText("Y/N20 bucks for a smoothie?\n")
    #         engine.selectedItem = "smoothie"
        
    #     else:
    #         engine.displayText("Sorry, but you can't carry\nany more of those.\n")

class ShopKey(ShopItem):
    def __init__(self, position=vec(0,0), display = False):
        super().__init__(position, "drops.png", (0,3),
                         animate=True, row=3, nFrames=4, display= display)

    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 18))
    
    def interact(self, engine):
        if self.display:
            engine.displayText("A key that'll unlock\nmany locks in Majestus.\n")
            return
        if INV["money"] < 30:
            engine.displayText("Sorry. It's 30 bucks if\nyou want that key.\n")
        elif INV["keys"] <= 8:
            engine.displayText("Y/N30 bucks for that key?")
            engine.selectedItem = "key"
        else:
            engine.displayText("Sorry, but you can't carry\nany more of those.\n")

class Syringe(ShopItem):
    """
    Syringe: Drain your own blood, which reduces your hp to 1/3 and increases your damage.
    After using it, you can restore your life by injecting your blood back into your body.
    """
    def __init__(self, position = vec(0,0), display = False):
        super().__init__(position, "Objects.png", (6,2),
                         animate = False, display=display)
    
    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 18))
    
    def interact(self, engine):
        if self.display:
            engine.displayText("It appears to be an\nextensively used syringe.\nYou could probably use it\nto drain your own blood.\nFortune does indeed favor\nthe brave after all...\n")
            return
        if INV["syringe"]:
            engine.displayText("I already sold you\nmy special syringe.\n")
        elif INV["money"] < 50:
            engine.displayText("Not enough for my syringe.&&\n")
        else:
            engine.displayText("Y/NThat's my special syringe.&&\nI'll sell it for 50 bucks.\n")
            engine.selectedItem = "syringe"

class ChanceEmblem(ShopItem):
    """
    Chance Emblem: Always ensure 1 hp after taking a fatal blow
    """
    def __init__(self, position, display = False):
        super().__init__(position, "Objects.png", (6,3),
                         animate = False, display=display)
    
    def get_interaction_rect(self):
        return pygame.Rect((self.position[0]-2, self.position[1]), (20, 18))

    def get_buy_text(self):
        if INV["chanceEmblem"]:
            return "I already sold you\none of these, bud.$$\nHas it come in handy?\n"
        
        return "Y/NYou want the %yChance Emblem% ?$$\nIt'll run you %g150 bucks% .\n"
    
    def get_info_text(self):
        if INV["chanceEmblem"]:
            return "How's my old %yChance Emblem%  doing?$$\nIt should make it a bit\ntougher for you to end up\nkickin' the bucket.\n"
        
        return "This sparkling, gold emblem will\nsave you from death,$$\ngranting you a second chance at life\nafter taking fatal damage.$$\nIt's expensive, but it's worth it,\nI'm tellin' ya!\n"

    def buy(self) -> str:
        if INV["money"] <= 100:
            return "That's not enough %gbucks%, man.$$\nActually, if you're looking for a way\nto %gcarry some more cash%~,\nyou should explore the %rgrotto%~ more.$$\nThere's another shop deeper in\nthe area.&&\nThey sell %gbigger wallets%~ there.\n"
        
        if INV["money"] < 150:
            return "Sorry, but you're gonna have to\nfind a few more %gbucks%  if you\nwant this.\n"
        
        INV["money"] -= 150
        INV["chanceEmblem"] = True

        return "    You bought the\n    [Chance Emblem]!$$\nYou'll survive any attack\nas long as you're above 1 HP!\n"
            
    