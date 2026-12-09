execute if score #active arena matches 1 run return 0
execute unless entity @e[type=player,name=Tester] run return run say Wait for Tester to join or respawn.

function arena:reset
summon minecraft:zombie 8.5 201 4.5 {Tags:["arena_trial"],IsBaby:0b,CanPickUpLoot:0b,PersistenceRequired:1b}
execute unless entity @e[tag=arena_trial] run return run say Mob failed to spawn.
data modify storage arena:trial mob set value "zombie"
scoreboard players set #active arena 1
say Started zombie trial.
