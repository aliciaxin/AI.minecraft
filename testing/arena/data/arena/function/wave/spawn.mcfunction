$execute unless data storage arena:trial {mob:"skeleton"} run summon minecraft:$(mob) ~ ~ ~ {Tags:["arena_trial","arena_wave"],IsBaby:0b,CanPickUpLoot:0b,PersistenceRequired:1b}
execute if data storage arena:trial {mob:"skeleton"} run summon minecraft:skeleton ~ ~ ~ {Tags:["arena_trial","arena_wave"],CanPickUpLoot:0b,PersistenceRequired:1b,HandItems:[{id:"minecraft:bow",count:1},{}]}
scoreboard players add #spawned arena 1

execute if score #spawned arena >= #wave arena run return 0
execute if score #spawned arena matches 5 positioned ~-3.2 ~ ~1.5 run return run function arena:wave/spawn with storage arena:trial
execute positioned ~0.8 ~ ~ run function arena:wave/spawn with storage arena:trial