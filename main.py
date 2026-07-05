@namespace
class SpriteKind:
    boundary = SpriteKind.create()


# ----------------------------
# Images
# ----------------------------

def ball_image():
    return img("""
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
    """)


def paddle_image():
    return img("""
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
    """)


def dart_paddle_image():
    return img("""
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
    """)


def enemy_paddle_image():
    return img("""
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
    """)


def enemy_hit_image():
    return img("""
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
    """)


# ----------------------------
# Game state
# ----------------------------

dart_mode = False
special_ready = False
slow_mode_enabled = False
ball_is_slowed = False

BALL_START_SPEED_X = 200
BALL_START_SPEED_Y = 200

PLAYER_X = 0
ENEMY_X = 160
CENTER_X = 80
CENTER_Y = 60


# ----------------------------
# Setup
# ----------------------------

energy_bar = statusbars.create(160, 4, StatusBarKind.energy)
energy_bar.max = 1
energy_bar.value = 0
energy_bar.set_status_bar_flag(StatusBarFlag.SMOOTH_TRANSITION, True)
energy_bar.position_direction(CollisionDirection.BOTTOM)
energy_bar.set_color(2, 5, 5)

info.set_score(0)

ball = sprites.create(ball_image(), SpriteKind.projectile)
ball.set_scale(0.125, ScaleAnchor.MIDDLE)
ball.set_position(CENTER_X, CENTER_Y)
ball.set_bounce_on_wall(True)
ball.set_velocity(BALL_START_SPEED_X, BALL_START_SPEED_Y)

player_paddle = sprites.create(paddle_image(), SpriteKind.player)
player_paddle.set_position(PLAYER_X, 65)
player_paddle.set_scale(1.5, ScaleAnchor.MIDDLE)
player_paddle.set_stay_in_screen(True)
controller.move_sprite(player_paddle, 0, 100)

enemy_paddle = sprites.create(enemy_paddle_image(), SpriteKind.enemy)
enemy_paddle.set_position(ENEMY_X, 65)
enemy_paddle.set_scale(1.5, ScaleAnchor.MIDDLE)


# ----------------------------
# Helper functions
# ----------------------------

def reset_ball():
    ball.set_kind(SpriteKind.projectile)
    ball.set_position(CENTER_X, CENTER_Y)
    ball.set_velocity(BALL_START_SPEED_X, BALL_START_SPEED_Y)
    ball.set_bounce_on_wall(True)


def bounce_ball_x():
    ball.set_velocity(0 - ball.vx, ball.vy)


def set_special_ready(value: bool):
    global special_ready

    special_ready = value

    if special_ready:
        energy_bar.value = energy_bar.max
    else:
        energy_bar.value = 0
        effects.clear_particles(energy_bar)


def stop_everything():
    ball.set_velocity(0, 0)
    player_paddle.set_velocity(0, 0)
    enemy_paddle.set_velocity(0, 0)


# ----------------------------
# Controls
# ----------------------------

def enable_slow_mode():
    global slow_mode_enabled
    slow_mode_enabled = True

controller.combos.attach_combo(
    controller.combos.id_to_string(controller.combos.ID.A),
    enable_slow_mode
)


def use_fire_attack():
    if not special_ready:
        return

    set_special_ready(False)
    stop_everything()

    ball.start_effect(effects.fire)
    pause(1000)

    ball.set_kind(SpriteKind.food)
    ball.set_velocity(50, 0)

    for index in range(3):
        ball.start_effect(effects.trail)
        pause(20)

    info.change_score_by(10)

controller.combos.attach_combo(
    controller.combos.id_to_string(controller.combos.ID.RIGHT),
    use_fire_attack
)


def activate_dart_mode():
    global dart_mode

    if energy_bar.value != energy_bar.max:
        return

    dart_mode = True
    player_paddle.set_image(dart_paddle_image())

    set_special_ready(False)

    ball.set_velocity(ball.vx * 2, ball.vy * 2)
    info.start_countdown(20)

controller.combos.attach_combo(
    controller.combos.id_to_string(controller.combos.ID.LEFT),
    activate_dart_mode
)


# ----------------------------
# Overlap events
# ----------------------------

def on_ball_hits_player(sprite, other_sprite):
    bounce_ball_x()
    info.change_score_by(1)

    if not dart_mode:
        energy_bar.value += 1

    set_special_ready(energy_bar.value == energy_bar.max)

sprites.on_overlap(SpriteKind.projectile, SpriteKind.player, on_ball_hits_player)


def on_ball_hits_enemy(sprite, other_sprite):
    bounce_ball_x()

sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_ball_hits_enemy)


def on_fire_attack_hits_enemy(sprite, other_sprite):
    ball.set_bounce_on_wall(False)

    enemy_paddle.set_image(enemy_hit_image())
    enemy_paddle.start_effect(effects.fire)
    enemy_paddle.start_effect(effects.disintegrate)

    pause(1000)

    effects.clear_particles(enemy_paddle)
    effects.clear_particles(ball)

    enemy_paddle.set_image(enemy_paddle_image())
    reset_ball()

sprites.on_overlap(SpriteKind.food, SpriteKind.enemy, on_fire_attack_hits_enemy)


# ----------------------------
# Countdown
# ----------------------------

def on_countdown_end():
    global dart_mode

    dart_mode = False
    player_paddle.set_image(paddle_image())

    ball.set_velocity(ball.vx / 2, ball.vy / 2)

info.on_countdown_end(on_countdown_end)


# ----------------------------
# Game loop
# ----------------------------

def update_enemy_and_dart_position():
    enemy_paddle.set_position(ENEMY_X, ball.y)

    if dart_mode:
        player_paddle.set_position(7, ball.y)

forever(update_enemy_and_dart_position)


def check_ball_out_of_bounds():
    if ball.x < 10:
        sprites.destroy(ball)

forever(check_ball_out_of_bounds)


def update_slow_mode():
    global ball_is_slowed

    if not slow_mode_enabled:
        return

    ball_is_close_to_player = ball.x - player_paddle.x < 15

    if ball_is_close_to_player and not ball_is_slowed:
        ball.set_velocity(ball.vx / 2, ball.vy / 2)
        ball_is_slowed = True

    elif not ball_is_close_to_player and ball_is_slowed:
        ball.set_velocity(ball.vx * 2, ball.vy * 2)
        ball_is_slowed = False

forever(update_slow_mode)


def show_special_ready_effect():
    if special_ready:
        energy_bar.start_effect(effects.ashes, 100)

forever(show_special_ready_effect)
