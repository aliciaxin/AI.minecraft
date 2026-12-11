const fs = require('fs')
const file = __dirname + '/trial-results.csv'
const header = 'Trial,Arena,Mob,Rollouts per Decision,Rollout Depth,Mobs Killed,Time (s),Result'

const searchCode = fs.readFileSync(__dirname + '/../mcts.py', 'utf8')
const settings = searchCode.match(/json\.dumps\(MonteCarloTreeSearch\(state,\s*(\d+),[^,\n]+,\s*(\d+)\)/) //inconsistances in python formating of this require the last part

function record(message, position) {
    if (position !== 'system') return
    const trial = message.match(/^ARENA_WAVES (zombie|spider|skeleton) (empty|pillars|corridor) (win|loss|timeout) (\d+) (\d+)$/)
    if (!trial) return

    const [, mob, arena, result, ticks, kills] = trial
    const seconds = Number(ticks) / 20
    const rollouts = settings ? settings[1] : ''
    const depth = settings ? settings[2] : ''

    if (!fs.existsSync(file)) fs.writeFileSync(file, header + '\n')
    const lines = fs.readFileSync(file, 'utf8').trim().split(/\r?\n/)
    if (lines[0] !== header) {
        console.error('Unexpected CSV header; not writing to', file)
        return
    }

    const row = [lines.length, arena, mob, rollouts, depth, kills, seconds, result].join(',')
    fs.appendFileSync(file, row + '\n')
    console.log(row)
}

module.exports = record
