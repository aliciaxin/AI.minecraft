execute if score #active arena matches 1 run return 0
execute unless entity @e[type=player,name=Tester] run return run say Wait for Tester to join
function arena:reset
summon minecraft:skeleton 8.5 201 4.5 {Tags:["arena_trial"],CanPickUpLoot:0b,PersistenceRequired:1b,HandItems:[{id:"minecraft:bow",count:1},{}]}
execute unless entity @e[tag=arena_trial] run return run say Mob failed to spawn.
data modify storage arena:trial mob set value "skeleton"
scoreboard players set #active arena 1
say Started skeleton trial.
