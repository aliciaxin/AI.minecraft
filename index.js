let model = null
let latestState = null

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

const python = spawn('python3', ['mcts.py'])

python.stdout.on('data', chunk => {
        console.log(chunk.toString())
        print(chunk.toString())
    })

    python.stderr.on('data', chunk => {
        console.error(chunk.toString())
    })

function statePasser(){

    latestState = model.getState()
    
    python.stdin.write(JSON.stringify(latestState) + '\n')
    

}
"sends information every half second once spawned"
bot.once('spawn', () => {
    model = initGameModel(bot)

    setInterval(statePasser, 500)

    bot.on('physicsTick', () => {   // tick counter
        model.tickTimers()
        // model.doAction(state,action)
    })
})
