@namespace
class SpriteKind:
    boundary = SpriteKind.create()

def on_combos_attach_combo():
    global i
    i = 1
controller.combos.attach_combo(controller.combos.id_to_string(controller.combos.ID.A),
    on_combos_attach_combo)

def on_combos_attach_combo2():
    global _45
    if _45 == 1:
        statusbar.value = 0
        _45 = 0
        effects.clear_particles(statusbar)
        mySprite.set_velocity(0, 0)
        myEnemy.set_velocity(0, 0)
        mySprite2.set_velocity(0, 0)
        mySprite.start_effect(effects.fire)
        pause(1000)
        mySprite.set_kind(SpriteKind.food)
        mySprite.set_velocity(50, 0)
        mySprite.start_effect(effects.trail)
        pause(20)
        mySprite.start_effect(effects.trail)
        pause(20)
        mySprite.start_effect(effects.trail)
        info.change_score_by(10)
controller.combos.attach_combo(controller.combos.id_to_string(controller.combos.ID.RIGHT),
    on_combos_attach_combo2)

def on_on_overlap(sprite, otherSprite):
    global _45
    mySprite.set_velocity(0 - mySprite.vx, mySprite.vy)
    info.change_score_by(1)
    if myDart == 0:
        statusbar.value += 1
    if statusbar.value == statusbar.max:
        _45 = 1
    else:
        _45 = 0
sprites.on_overlap(SpriteKind.projectile, SpriteKind.player, on_on_overlap)

def on_countdown_end():
    global myDart
    myDart = 0
    mySprite.set_velocity(mySprite.vx / 2, mySprite.vy / 2)
    mySprite2.set_image(img("""
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        """))
info.on_countdown_end(on_countdown_end)

def on_on_overlap2(sprite2, otherSprite2):
    mySprite.set_velocity(0 - mySprite.vx, mySprite.vy)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap2)

def on_combos_attach_combo3():
    global myDart
    if statusbar.value == statusbar.max:
        myDart = 1
        mySprite2.set_image(img("""
            . . . . . . . . . 9 9 9 6 . . .
            . . . . . . . . . 9 9 9 6 . . .
            . . . . . . . . . 9 9 9 . 6 . .
            . . . . . . . . . 9 9 9 . 6 . .
            . . . . . . . . . 9 9 9 . 9 6 .
            . . . . . . . . . 9 9 9 . . 6 .
            . . . . . . . . . 9 9 9 . . 9 6
            . . . . . . . . . 9 9 9 . . . 6
            . . . . . . . . . 9 9 9 . . . 6
            . . . . . . . . . 9 9 9 . . 9 6
            . . . . . . . . . 9 9 9 . . 6 .
            . . . . . . . . . 9 9 9 . 9 6 .
            . . . . . . . . . 9 9 9 . 6 . .
            . . . . . . . . . 9 9 9 . 6 . .
            . . . . . . . . . 9 9 9 6 . . .
            . . . . . . . . . 9 9 9 6 . . .
            """))
        statusbar.value = 0
        effects.clear_particles(statusbar)
        mySprite.set_velocity(mySprite.vx * 2, mySprite.vy * 2)
        info.start_countdown(20)
controller.combos.attach_combo(controller.combos.id_to_string(controller.combos.ID.LEFT),
    on_combos_attach_combo3)

def on_on_overlap3(sprite3, otherSprite3):
    mySprite.set_bounce_on_wall(False)
    myEnemy.set_image(img("""
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . 1 . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 . . . 1 . . . . . . . . . .
        . . 1 . 1 . . 1 . . . . . . . .
        . . . . . . 1 . . . . . . . . .
        1 . . . . . . . . . . . . . . .
        1 1 1 . 1 1 . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . 1 . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        """))
    myEnemy.start_effect(effects.fire)
    myEnemy.start_effect(effects.disintegrate)
    pause(1000)
    effects.clear_particles(myEnemy)
    effects.clear_particles(mySprite)
    myEnemy.set_image(img("""
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        """))
    mySprite.set_position(80, 60)
    mySprite.set_kind(SpriteKind.projectile)
    mySprite.set_velocity(50, 50)
    mySprite.set_bounce_on_wall(True)
sprites.on_overlap(SpriteKind.food, SpriteKind.enemy, on_on_overlap3)

myDart = 0
i = 0
myEnemy: Sprite = None
mySprite2: Sprite = None
mySprite: Sprite = None
statusbar: StatusBarSprite = None
_45 = 0
statusbar = statusbars.create(160, 4, StatusBarKind.energy)
statusbar.max = 1
statusbar.set_status_bar_flag(StatusBarFlag.SMOOTH_TRANSITION, True)
statusbar.position_direction(CollisionDirection.BOTTOM)
statusbar.value = 0
statusbar.set_color(2, 5, 5)
info.set_score(0)
mySprite = sprites.create(img("""
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
        """),
    SpriteKind.projectile)
mySprite.set_scale(0.125, ScaleAnchor.MIDDLE)
mySprite.set_position(80, 60)
mySprite2 = sprites.create(img("""
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        . . . . . . . . . . . . . 1 1 1
        """),
    SpriteKind.player)
mySprite2.set_position(0, 65)
controller.move_sprite(mySprite2, 0, 100)
myEnemy = sprites.create(img("""
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        1 1 1 . . . . . . . . . . . . .
        """),
    SpriteKind.enemy)
myEnemy.set_position(160, 65)
mySprite2.set_scale(1.5, ScaleAnchor.MIDDLE)
myEnemy.set_scale(1.5, ScaleAnchor.MIDDLE)
mySprite.set_bounce_on_wall(True)
mySprite.set_velocity(50, 50)
mySprite2.set_stay_in_screen(True)

def on_forever():
    if mySprite.x < 10:
        sprites.destroy(mySprite)
forever(on_forever)

def on_forever2():
    while mySprite.x - mySprite2.x < 15 and i == 1:
        mySprite.set_velocity(mySprite.vx / 2, mySprite.vy / 2)
    while not (mySprite.x - mySprite2.x < 15) and i == 1:
        mySprite.set_velocity(mySprite.vx * 2, mySprite.vy * 2)
forever(on_forever2)

def on_forever3():
    while _45 == 1:
        statusbar.start_effect(effects.ashes, 999999999)
        pause(1)
forever(on_forever3)

def on_forever4():
    myEnemy.set_position(160, mySprite.y)
    if myDart == 1:
        mySprite2.set_position(7, mySprite.y)
forever(on_forever4)
