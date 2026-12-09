
const fs = require('fs')
const file = __dirname + '/results.csv'
const agent = process.argv[2] || 'baseline' 

function record(message) {
    if (!message.startsWith('ARENA ')) return //doesn't recive ordenary chat messages  

    const parts = message.split(' ')
    const mob = parts[1]
    const result = parts[2]
    const seconds = Number(parts[3]) / 20
    const health = Number(parts[4]) / 100

    if (!fs.existsSync(file)) {
        console.log('results.csv not found')
        return
    }

    // Count the existing lines to get the trial number
    const trial = fs.readFileSync(file, 'utf8').trim().split('\n').length

    const row = [trial, agent, mob, result, seconds, health].join(',')
    fs.appendFileSync(file, row + '\n')

    console.log(row)
}

module.exports = record
