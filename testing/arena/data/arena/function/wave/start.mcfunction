execute if score #active arena matches 1 run return run say trial is already running. Use /function arena:reset to cancel it
execute unless entity @e[type=player,name=Tester] run return run say Tester has not joined or respawned
execute unless data storage arena:trial room run function arena:empty
function arena:reset
$data modify storage arena:trial mob set value "$(mob)"
scoreboard players set #active arena 1
scoreboard players set #wave arena 0
scoreboard players set #left arena 0
$tellraw Tester "ARENA_START $(mob)"
function arena:wave/next