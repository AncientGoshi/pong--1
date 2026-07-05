namespace SpriteKind {
    export const boundary = SpriteKind.create()
}

//  ----------------------------
//  Images
//  ----------------------------
function ball_image(): Image {
    return img`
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
    `
}

function paddle_image(): Image {
    return img`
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
    `
}

function dart_paddle_image(): Image {
    return img`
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
    `
}

function enemy_paddle_image(): Image {
    return img`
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
    `
}

function enemy_hit_image(): Image {
    return img`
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
    `
}

//  ----------------------------
//  Game state
//  ----------------------------
let dart_mode = false
let special_ready = false
let slow_mode_enabled = false
let ball_is_slowed = false
let BALL_START_SPEED_X = 200
let BALL_START_SPEED_Y = 200
let PLAYER_X = 0
let ENEMY_X = 160
let CENTER_X = 80
let CENTER_Y = 60
//  ----------------------------
//  Setup
//  ----------------------------
let energy_bar = statusbars.create(160, 4, StatusBarKind.Energy)
energy_bar.max = 1
energy_bar.value = 0
energy_bar.setStatusBarFlag(StatusBarFlag.SmoothTransition, true)
energy_bar.positionDirection(CollisionDirection.Bottom)
energy_bar.setColor(2, 5, 5)
info.setScore(0)
let ball = sprites.create(ball_image(), SpriteKind.Projectile)
ball.setScale(0.125, ScaleAnchor.Middle)
ball.setPosition(CENTER_X, CENTER_Y)
ball.setBounceOnWall(true)
ball.setVelocity(BALL_START_SPEED_X, BALL_START_SPEED_Y)
let player_paddle = sprites.create(paddle_image(), SpriteKind.Player)
player_paddle.setPosition(PLAYER_X, 65)
player_paddle.setScale(1.5, ScaleAnchor.Middle)
player_paddle.setStayInScreen(true)
controller.moveSprite(player_paddle, 0, 100)
let enemy_paddle = sprites.create(enemy_paddle_image(), SpriteKind.Enemy)
enemy_paddle.setPosition(ENEMY_X, 65)
enemy_paddle.setScale(1.5, ScaleAnchor.Middle)
//  ----------------------------
//  Helper functions
//  ----------------------------
function reset_ball() {
    ball.setKind(SpriteKind.Projectile)
    ball.setPosition(CENTER_X, CENTER_Y)
    ball.setVelocity(BALL_START_SPEED_X, BALL_START_SPEED_Y)
    ball.setBounceOnWall(true)
}

function bounce_ball_x() {
    ball.setVelocity(0 - ball.vx, ball.vy)
}

function set_special_ready(value: boolean) {
    
    special_ready = value
    if (special_ready) {
        energy_bar.value = energy_bar.max
    } else {
        energy_bar.value = 0
        effects.clearParticles(energy_bar)
    }
    
}

function stop_everything() {
    ball.setVelocity(0, 0)
    player_paddle.setVelocity(0, 0)
    enemy_paddle.setVelocity(0, 0)
}

//  ----------------------------
//  Controls
//  ----------------------------
controller.combos.attachCombo(controller.combos.idToString(controller.combos.ID.A), function enable_slow_mode() {
    
    slow_mode_enabled = true
})
controller.combos.attachCombo(controller.combos.idToString(controller.combos.ID.right), function use_fire_attack() {
    if (!special_ready) {
        return
    }
    
    set_special_ready(false)
    stop_everything()
    ball.startEffect(effects.fire)
    pause(1000)
    ball.setKind(SpriteKind.Food)
    ball.setVelocity(50, 0)
    for (let index = 0; index < 3; index++) {
        ball.startEffect(effects.trail)
        pause(20)
    }
    info.changeScoreBy(10)
})
controller.combos.attachCombo(controller.combos.idToString(controller.combos.ID.left), function activate_dart_mode() {
    
    if (energy_bar.value != energy_bar.max) {
        return
    }
    
    dart_mode = true
    player_paddle.setImage(dart_paddle_image())
    set_special_ready(false)
    ball.setVelocity(ball.vx * 2, ball.vy * 2)
    info.startCountdown(20)
})
//  ----------------------------
//  Overlap events
//  ----------------------------
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Player, function on_ball_hits_player(sprite: Sprite, other_sprite: Sprite) {
    bounce_ball_x()
    info.changeScoreBy(1)
    if (!dart_mode) {
        energy_bar.value += 1
    }
    
    set_special_ready(energy_bar.value == energy_bar.max)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function on_ball_hits_enemy(sprite: Sprite, other_sprite: Sprite) {
    bounce_ball_x()
})
sprites.onOverlap(SpriteKind.Food, SpriteKind.Enemy, function on_fire_attack_hits_enemy(sprite: Sprite, other_sprite: Sprite) {
    ball.setBounceOnWall(false)
    enemy_paddle.setImage(enemy_hit_image())
    enemy_paddle.startEffect(effects.fire)
    enemy_paddle.startEffect(effects.disintegrate)
    pause(1000)
    effects.clearParticles(enemy_paddle)
    effects.clearParticles(ball)
    enemy_paddle.setImage(enemy_paddle_image())
    reset_ball()
})
//  ----------------------------
//  Countdown
//  ----------------------------
info.onCountdownEnd(function on_countdown_end() {
    
    dart_mode = false
    player_paddle.setImage(paddle_image())
    ball.setVelocity(ball.vx / 2, ball.vy / 2)
})
//  ----------------------------
//  Game loop
//  ----------------------------
forever(function update_enemy_and_dart_position() {
    enemy_paddle.setPosition(ENEMY_X, ball.y)
    if (dart_mode) {
        player_paddle.setPosition(7, ball.y)
    }
    
})
forever(function check_ball_out_of_bounds() {
    if (ball.x < 10) {
        sprites.destroy(ball)
    }
    
})
forever(function update_slow_mode() {
    
    if (!slow_mode_enabled) {
        return
    }
    
    let ball_is_close_to_player = ball.x - player_paddle.x < 15
    if (ball_is_close_to_player && !ball_is_slowed) {
        ball.setVelocity(ball.vx / 2, ball.vy / 2)
        ball_is_slowed = true
    } else if (!ball_is_close_to_player && ball_is_slowed) {
        ball.setVelocity(ball.vx * 2, ball.vy * 2)
        ball_is_slowed = false
    }
    
})
forever(function show_special_ready_effect() {
    if (special_ready) {
        energy_bar.startEffect(effects.ashes, 100)
    }
    
})
