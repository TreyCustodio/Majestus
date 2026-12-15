#   List of Bugs to Fix and Tasks to Complete

##  Level Design
- start with an image file
- map each 16x16 grid element to an I-block of the same size


##  Collision Detection
- More precise algorithm
- Given an entity and a block that it could collide with.
- On each frame:
    1. Determine where the entity will be on the next frame based on its velocity
    2. Determine the first object the entity collides with
    3. Update the entity's position to prevent it from colliding



##  Text Display
- Fix shading on characters
- Fix box on closing animation
- Make new text sfx
- Fix *skip dialogue* option



##  Pausing
- press start to pause
- open up the menu
- equip your attacks
- add a fade out into the pause screen



## Shop Scripting
### Items
- *Can only hold 9 of any item*
- This may change to *99*

### Wallets
- Start with $100 max.
- Each wallet has a different name
- Each wallet upgrade increases your max money by $100
    1. Wavering Grotto West Shop
    2. Stardust Quarry
    3. Chapel Hall Jeemer Town Shop
    4. Scorching Fields South Shop
    5. Icicle Isles
    6. Thunder Tower
    7. Gale Grove
    8. Raphael's Tomb
        - *Final Wallet*
        - Can only buy this one if you have all the others
        - Lets you carry $1,000!

### Southern Grotto Shop
- [Shop Open 1] "Could you kill my neighbor?"
- [Shop Open 2] "Thank you"

- [Shop Close 1] "Please..."
- [Shop Close 2] "Have you explored the Eastern Side of the grotto yet?"

1. Beer $50
    - a local drink brewed in **Scorching Fields**.
    - Makes you move a bit slower, but increases your
    - total damage output for a brief period of time.
    - You must have an Id to purchase it...
2. Jeemer Juice $10
    - a freshly blended juice made from
    - the heartiest fruits in Wavering Grotto.
    - Restores 5 health lickity split.
3. Delectable Smoothie $70
    - The tastiest drink you can find in Majestus!
    - Restores a whopping 10 health!
4. Chance Emblem $150

### Western Grotto Shop
- [Shop Open 1]
    - "Boy, I sure hope you love references!"
    - "Because man, this is really expensive!"
- [Shop Close 1]
    - "I hear the shops in the other"
    - "six realms of Majestus also sell wallets."
    - "If I were in shape for adventuring like you,
    - "I would try to become the richest man in the world."
1. Beer $50
2. Smoothie $70
3. Key $400 or $300
    - a key that can open a variety of locks,
    - allowing you to skip any puzzles you might find
    - particularly tricky.
4. Wallet $100 -> Jeemer Juice $10


### Chapel Hall Shop 1 - Jeemer Town General Store
1. Jeemer Juice $10
2. Delectable Smoothie $70
3. Beer $50
4. Can o' Speed $120

### Chapel Hall Shop 2 - Ghastly Goods
- Shopkeeper was a ghost hunter
- Sells consumables and some of his prized possessions
1. Shopkeeper's Flute $250
    - A mysterious flute I found while hunting ghosts
    - with my vacuum cleaner back in the day.
    - If you play it, it summons the soul of the
    - very first shopkeeper to live in Majestus.
    - He will take you to any shop that you have
    - previously visited in the blink of an eye!
2. Spooky Wallet $100
3. Syringe $100
    - It's an old syringe I stole from one of my
    - Doctor buddies.
    - He was cool with it.
    - If you're feeling risky, you can purposely
    - Drain your blood to reduce your health.
    - But why would you ever want to do that...?
4. Ghost Slayer $325
    - A powerful ranged weapon that I created myself
    - To help me turn the haunters into the hunted!
    - Any Phantom who steps into this beam of light
    - will surely be remiss!
    - It can even damage them when they're completely invisible!

### Scorching Fields North Shop
1. Jeemer Juice $10
2. Smoothie $70
3. Mysterious Plant $50
4. Joint $120

### Scorching Fields South Shop
1. Jeemer Juice $10
2. Smoothie $70
3. Bombofauns(x10) $50
4. Molten Wallet $100 -> Joint $120


##  Enemies
- Keep arrows attached to enemy's body



## Maps
### Wavering Grotto -> Brown or Blue
### Chapel Hall -> Red
### Scorching Fields -> Orange



##  Player
### Regular run ability
- just doubles your velocity
- lets you change directions
### Ice skates
- triples your velocity
- freezes enemies on contact and **knocks you back**
- cannot change directions while running
### Sprites
- only change sprite color on ice skate run animation



##  Drops
- animate the drop above the player's head
- probably need to create a new object in HudManager class
    - **replica** object

###  Replica Objects
- animated sprites that do not affect anything in the world
- they just animate and add visual effect to the game
- Replica = an Animated object
    - fileName,
    - nFrames,
    - row,
    - fps,