/*
player invisibility frames = 10 ticks
zombie invisibility frames = 10 ticks

zombie "attack cooldown" = 20 ticks (governed by attack speed) 
player "attack cooldown" with: (also governed by attack speed) *reaching 100% charge*
- fist = 5 ticks
- swords = 12.5 ticks
- stone axes = 25 ticks
- diamond/netherite axes = 20 ticks

player eye-height: 1.62 blocks
zombie hitbox = 1.95 blocks

player attack range = 3.0 blocks
zombie attack range = 1.5 blocks (?)

playerCooldown = 12.5 ticks

*/
    const weapon = {
        baseDamage: 6.0,  // iron sword
        critMultiplier: 1.5
        // could add respective cooldown ticks but not necessary rn
    }

    const actions = [
        'fwd_attk',       // move forward and swing when cooldown is complete and when within 3.0 blocks
        'back_attk',      // move backward and swing when cooldown is complete and when within 3.0 blocks
        'backwrd',        // move backward when within __ blocks
        'jump_fwd_attk',  // jump forward and swing
        'wait'            // remain still and swing when cooldown is complete and when within 3.0 blocks

    ]

// set up function 
function initGameModel(bot) {
    let playerCooldown = 0
    let playerInvframes = 0

    let zombieCooldown = 0
    let zombieInvframes = 0
    let zombieHealth = 20   // standard zombie's full health

    let zombieID = null

    // counts down timers by 1 each tick 
    function tickTimers() {
        if (playerCooldown > 0) playerCooldown--
        if (playerInvframes > 0) playerInvframes--
        if (zombieCooldown > 0) zombieCooldown--
        if (zombieInvframes > 0) zombieInvframes--
    }


    // if an entity is hurt, check if it was the player or the zombie and update invisibiltiy frames accordingly
    bot.on('entityHurt', (entity) => {
        if (entity.id == zombieID){
            zombieInvframes = 10
        } else if (entity.id == bot.entity.id) {
            playerInvframes = 10
            zombieCooldown = 20  // zombie has damaged player
        }
    })

    function getState() {
        const isZombie = (entity) => entity.type === 'hostile' // returns true if entity type is 'hostile'
        const closestZombie = bot.nearestEntity(isZombie)   // returns the closest zombie to bot

        // if no zombie is in range or zombie has been killed
        if (!closestZombie){
            zombieID = null

            return{     // return player stats
                health: bot.health,
                position: { 
                    x: bot.entity.position.x, 
                    y: bot.entity.position.y, 
                    z: bot.entity.position.z 
                },
                velocity: { 
                    x: bot.entity.velocity.x, 
                    y: bot.entity.velocity.y, 
                    z: bot.entity.velocity.z 
                },
                onGround: bot.entity.onGround,
                attackCooldown: playerCooldown,
                invulnTicks: playerInvframes,
                nearestMonster: null  // win condition reached
            }
        }

        // zombie is in range
        if (closestZombie.id !== zombieID){  // if different/new zombie is being faced
            zombieID = closestZombie.id
            zombieHealth = 20 // reset zombie health
        }

        const eyeHeight = bot.entity.position.offset(0,1.62,0)   
        const hitTarget = closestZombie.position.offset(0, 1.0, 0)    // aim for rough middle of zombie hitbox

        return {
            health: bot.health,
            position: {
                x: bot.entity.position.x,
                y: bot.entity.position.y,
                z: bot.entity.position.z
            },
            velocity: {
                x: bot.entity.velocity.x,
                y: bot.entity.velocity.y,
                z: bot.entity.velocity.z
            },
            onGround: bot.entity.onGround,
            attackCooldown: playerCooldown,
            invulnTicks: playerInvframes,
            nearestMonster: {
                health: closestZombie.health ?? zombieHealth,
                monsterPosition: {
                    x: closestZombie.position.x,
                    y: closestZombie.position.y,
                    z: closestZombie.position.z
                },
                distance: eyeHeight.distanceTo(hitTarget),
                diff_y: closestZombie.position.y - bot.entity.position.y,     // relevant for crit hits
                attackCooldown: zombieCooldown,
                invulnTicks: zombieInvframes
            }
        }
    }



    function doAction(state, action) {
        const zombie = bot.nearestEntity(e => e.type === 'hostile')

        if (!zombie || !state.nearestMonster){
            // stop moving
            bot.clearControlStates()
            return
        }

        // auto aim at zombie, thank you Alicia :)
        bot.lookAt(zombie.position.offset(0,1,0), true)   // added offset so bot is looking at zombie mid-region, can be adjusted later on

        // movement controls
        bot.setControlState('forward', action === 'fwd_attk' || action === 'jump_fwd_attk')
        bot.setControlState('back', action === 'back_attk' || action === 'backwrd')
        bot.setControlState('jump', action === 'jump_fwd_attk' && bot.entity.onGround)

        const distance = state.nearestMonster.distance  // eye-to-zombie distance
        const isFalling = !bot.entity.onGround && bot.entity.velocity.y < 0 // is condition for crit hit being reached?

        if (playerCooldown === 0 && distance <= 3.0){
            if (action != 'jump_fwd_attk' || isFalling){   // if action is a grounded attack or bot is falling during a jump attack
                bot.attack(zombie)
                playerCooldown = 13 // rounded up for simplicity (maybe update with weapon const)
                const damage = isFalling ? weapon.baseDamage * weapon.critMultiplier : weapon.baseDamage
                zombieHealth -= damage // damage dealt to zombie deducted
            }
        }
    }

    function stepState(state, action){
        const next = JSON.parse(JSON.stringify(state))
        if (!next.nearestMonster) return next

        const opp = next.nearestMonster

        // update timers
        if (next.attackCooldown > 0) next.attackCooldown--
        if (next.invulnTicks > 0) next.invulnTicks--
        if (opp.attackCooldown > 0) opp.attackCooldown--
        if (opp.invulnTicks > 0) opp.invulnTicks--

        // minecraft's player walking speed is ~0.21 blocks/tick
        if (action === 'fwd_attk' || action === 'jump_fwd_attk') {  // bot moves closer to mob
            opp.distance -= 0.21
        } else if (action === 'back_attk' || action === 'backwrd') {    // bot moves further away from mob
            opp.distance += 0.21
        }

        // minecraft's jump height is 0.42 blocks/tick
        if (action === 'jump_fwd_attk' && next.onGround) {
            next.velocity.y = 0.42
            next.onGround = false
        }
        if (!next.onGround) {        // bot is not on ground
            next.velocity.y -= 0.08  // minecraft subtracts 0.08 from velocity.y
            next.velocity.y *= 0.98  // minecraft multiplies velocity.y by 0.98 
            
            opp.diff_y -= next.velocity.y // diff_y = zombie.position.y - bot.entity.position.y

            // bot has reached the ground
            if (opp.diff_y >= 0) {
                opp.diff_y = 0        // reset diff_y
                next.velocity.y = 0
                next.onGround = true
            }
        }

        // zombie chasing bot
        if (opp.distance > 1.5){
            opp.distance -= 0.23  // assuming zombie speed is ~0.23 blocks/tick
        }

        // bot attacking
        if (opp.distance <= 3.0 && next.attackCooldown === 0 && opp.invulnTicks === 0) {
            const isCrit = !next.onGround && next.velocity.y < 0
            opp.health -= isCrit ? weapon.baseDamage * weapon.critMultiplier : weapon.baseDamage
            opp.distance += isCrit ? 1.2 : 0.8   // knockback placehodler
            next.attackCooldown = 13 // rounded up for simplicity
            opp.invulnTicks = 10
        }

        // zombie attacking
        if (opp.distance <= 1.8 && opp.attackCooldown === 0 && next.invulnTicks === 0) {
            next.health -= 3.0
            opp.attackCooldown = 20
            next.invulnTicks = 10
        }

        return next
    }

   return { actions, tickTimers, getState, doAction, stepState }
}

module.exports = { initGameModel }   // export initGameModel