namespace SpriteKind {
    export const boundary = SpriteKind.create()
}

controller.combos.attachCombo(controller.combos.idToString(controller.combos.ID.A), function on_combos_attach_combo() {
    
    i = 1
})
controller.combos.attachCombo(controller.combos.idToString(controller.combos.ID.right), function on_combos_attach_combo2() {
    
    if (_45 == 1) {
        statusbar.value = 0
        _45 = 0
        effects.clearParticles(statusbar)
        mySprite.setVelocity(0, 0)
        myEnemy.setVelocity(0, 0)
        mySprite2.setVelocity(0, 0)
        mySprite.startEffect(effects.fire)
        pause(1000)
        mySprite.setKind(SpriteKind.Food)
        mySprite.setVelocity(50, 0)
        mySprite.startEffect(effects.trail)
        pause(20)
        mySprite.startEffect(effects.trail)
        pause(20)
        mySprite.startEffect(effects.trail)
        info.changeScoreBy(10)
    }
    
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Player, function on_on_overlap(sprite: Sprite, otherSprite: Sprite) {
    
    mySprite.setVelocity(0 - mySprite.vx, mySprite.vy)
    info.changeScoreBy(1)
    if (myDart == 0) {
        statusbar.value += 1
    }
    
    if (statusbar.value == statusbar.max) {
        _45 = 1
    } else {
        _45 = 0
    }
    
})
info.onCountdownEnd(function on_countdown_end() {
    
    myDart = 0
    mySprite.setVelocity(mySprite.vx / 2, mySprite.vy / 2)
    mySprite2.setImage(img`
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
        `)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function on_on_overlap2(sprite2: Sprite, otherSprite2: Sprite) {
    mySprite.setVelocity(0 - mySprite.vx, mySprite.vy)
})
controller.combos.attachCombo(controller.combos.idToString(controller.combos.ID.left), function on_combos_attach_combo3() {
    
    if (statusbar.value == statusbar.max) {
        myDart = 1
        mySprite2.setImage(img`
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
            `)
        statusbar.value = 0
        effects.clearParticles(statusbar)
        mySprite.setVelocity(mySprite.vx * 2, mySprite.vy * 2)
        info.startCountdown(20)
    }
    
})
sprites.onOverlap(SpriteKind.Food, SpriteKind.Enemy, function on_on_overlap3(sprite3: Sprite, otherSprite3: Sprite) {
    mySprite.setBounceOnWall(false)
    myEnemy.setImage(img`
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
        `)
    myEnemy.startEffect(effects.fire)
    myEnemy.startEffect(effects.disintegrate)
    pause(1000)
    effects.clearParticles(myEnemy)
    effects.clearParticles(mySprite)
    myEnemy.setImage(img`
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
        `)
    mySprite.setPosition(80, 60)
    mySprite.setKind(SpriteKind.Projectile)
    mySprite.setVelocity(50, 50)
    mySprite.setBounceOnWall(true)
})
let myDart = 0
let i = 0
let myEnemy : Sprite = null
let mySprite2 : Sprite = null
let mySprite : Sprite = null
let statusbar : StatusBarSprite = null
let _45 = 0
statusbar = statusbars.create(160, 4, StatusBarKind.Energy)
statusbar.max = 1
statusbar.setStatusBarFlag(StatusBarFlag.SmoothTransition, true)
statusbar.positionDirection(CollisionDirection.Bottom)
statusbar.value = 0
statusbar.setColor(2, 5, 5)
info.setScore(0)
mySprite = sprites.create(img`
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
        `, SpriteKind.Projectile)
mySprite.setScale(0.125, ScaleAnchor.Middle)
mySprite.setPosition(80, 60)
mySprite2 = sprites.create(img`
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
        `, SpriteKind.Player)
mySprite2.setPosition(0, 65)
controller.moveSprite(mySprite2, 0, 100)
myEnemy = sprites.create(img`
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
        `, SpriteKind.Enemy)
myEnemy.setPosition(160, 65)
mySprite2.setScale(1.5, ScaleAnchor.Middle)
myEnemy.setScale(1.5, ScaleAnchor.Middle)
mySprite.setBounceOnWall(true)
mySprite.setVelocity(50, 50)
mySprite2.setStayInScreen(true)
forever(function on_forever() {
    if (mySprite.x < 10) {
        sprites.destroy(mySprite)
    }
    
})
forever(function on_forever2() {
    while (mySprite.x - mySprite2.x < 15 && i == 1) {
        mySprite.setVelocity(mySprite.vx / 2, mySprite.vy / 2)
    }
    while (!(mySprite.x - mySprite2.x < 15) && i == 1) {
        mySprite.setVelocity(mySprite.vx * 2, mySprite.vy * 2)
    }
})
forever(function on_forever3() {
    while (_45 == 1) {
        statusbar.startEffect(effects.ashes, 999999999)
        pause(1)
    }
})
forever(function on_forever4() {
    myEnemy.setPosition(160, mySprite.y)
    if (myDart == 1) {
        mySprite2.setPosition(7, mySprite.y)
    }
    
})
