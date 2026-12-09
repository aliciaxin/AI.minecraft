# Wait for Tester to respawn before resetting.
execute if score #reset arena matches 1 if entity @e[type=player,name=Tester] run function arena:reset
execute unless score #active arena matches 1 run return 0

# disconnecting cancels the trial.
execute unless entity @a[name=Tester] run scoreboard players set #reset arena 1
execute unless entity @a[name=Tester] run return run scoreboard players set #active arena 0

scoreboard players add #time arena 1
# Store hundredths of a health point (scoreboard values are integers).
execute store result score #health arena run data get entity Tester Health 100

# Check death last so it takes priority in the case of tie
execute if score #time arena matches 600.. run data modify storage arena:trial result set value "timeout"
execute unless entity @e[tag=arena_trial] run data modify storage arena:trial result set value "win"
execute if score Tester arenaDeaths matches 1.. run scoreboard players set #health arena 0
execute if score #health arena matches 0 run data modify storage arena:trial result set value "loss"

execute if data storage arena:trial result run function arena:finish
