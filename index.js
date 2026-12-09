const mineflayer = require('mineflayer')
const {spawn} = require('child_process')

const { initGameModel } = require('./gameModel') // importing game model

const bot = mineflayer.createBot({
    host : 'localhost',
    port : 60410,
    username : 'Tester'
})

const record = require('./testing/record')
bot.on('messagestr', record)

const python = spawn('python3', ['evaluator.py'])

python.stdout.on('data', chunk => {
        console.log(chunk.toString())
    })

    python.stderr.on('data', chunk => {
        console.error(chunk.toString())
    })

function statePasser(){

    const playerFilter = (entity) => entity.type === 'mob'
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
bot.once('spawn', () => {
    const model = initGameModel(bot)

    setInterval(statePasser, 500)

    bot.on('physicsTick', () => {   // tick counter
        model.tickTimers()
    })
})
