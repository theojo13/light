def on_overlap_tile(sprite2, location2):
    global k
    k = 1
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        chestClosed
        """),
    on_overlap_tile)

def on_b_pressed():
    global projectile
    if k == 1:
        projectile = sprites.create_projectile_from_sprite(img("""
                . . . . . . . . . . b 5 b . . .
                . . . . . . . . . b 5 b . . . .
                . . . . . . b b b b b b . . . .
                . . . . . b b 5 5 5 5 5 b . . .
                . . . . b b 5 d 1 f 5 5 d f . .
                . . . . b 5 5 1 f f 5 d 4 c . .
                . . . . b 5 5 d f b d d 4 4 . .
                . b b b d 5 5 5 5 5 4 4 4 4 4 b
                b d d d b b d 5 5 4 4 4 4 4 b .
                b b d 5 5 5 b 5 5 5 5 5 5 b . .
                c d c 5 5 5 5 d 5 5 5 5 5 5 b .
                c b d c d 5 5 b 5 5 5 5 5 5 b .
                . c d d c c b d 5 5 5 5 5 d b .
                . . c b d d d d d 5 5 5 b b . .
                . . . c c c c c c c c b b . . .
                . . . . . . . . . . . . . . . .
                """),
            mySprite,
            50,
            50)
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_overlap_tile2(sprite, location):
    game.game_over(True)
scene.on_overlap_tile(SpriteKind.player,
    assets.tile("""
        myTile
        """),
    on_overlap_tile2)

projectile: Sprite = None
k = 0
mySprite: Sprite = None
mySprite = sprites.create(img("""
        . . . . . . 2 2 2 2 . . . . . .
        . . . . 2 2 3 3 3 3 2 e . . . .
        . . . 2 3 d 1 1 d d 3 2 e . . .
        . . 2 3 1 d 3 3 3 d d 3 e . . .
        . 2 3 1 3 3 3 3 3 d 1 3 b e . .
        . 2 1 d 3 3 3 3 d 3 3 1 3 b b .
        2 3 1 d 3 3 1 1 3 3 3 1 3 4 b b
        2 d 3 3 d 1 3 1 3 3 3 1 3 4 4 b
        2 d 3 3 3 1 3 1 3 3 3 1 b 4 4 e
        2 d 3 3 3 1 1 3 3 3 3 1 b 4 4 e
        e d 3 3 3 3 d 3 3 3 d d b 4 4 e
        e d d 3 3 3 d 3 3 3 1 3 b 4 b e
        e 3 d 3 3 1 d d 3 d 1 b b e e .
        . e 3 1 1 d d 1 1 1 b b e e e .
        . . e 3 3 3 3 3 3 b e e e e . .
        . . . e e e e e e e e e e . . .
        """),
    SpriteKind.player)
mySprite.set_velocity(50, 50)
k = 0
scene.camera_follow_sprite(mySprite)
controller.move_sprite(mySprite)