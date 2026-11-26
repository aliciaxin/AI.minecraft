const mineflayer = require('mineflayer')
const {spawn} = require('child_process')

const bot = mineflayer.createBot({
    host : 'localhost',
    port : 54910,
    username : 'Tester'
})

const python = spawn('python3', ['evaluator.py'])

function statePasser(){

    const playerFilter = (entity) => entity.type === 'monster'
    const nearestEntity = bot.nearestEntity(playerFilter)

    const state = {
    health: bot.health,
    position: {
        x: bot.entity.position.x,
        y: bot.entity.position.y,
        z: bot.entity.position.z
      },
    nearestMonster: nearestEntity ? {
        monsterPosition: {
            x: nearestEntity.position.x,
            y: nearestEntity.position.y,
            z: nearestEntity.position.z
        },
        distance: bot.entity.position.distanceTo(nearestEntity.position)
        } :null
    }
    python.stdin.write(JSON.stringify(state) + '\n')

}
"sends information every half second once spawned"
if (bot.entity = spawned) then
   setInterval(statePasser, 500)

