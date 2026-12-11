execute unless score #active arena matches 1 run return 0
execute unless score #left arena matches 0 run return 0
execute if score #wave arena matches 10.. run return 0
scoreboard players add #wave arena 1
scoreboard players operation #left arena = #wave arena
scoreboard players set #spawned arena 0
scoreboard players set #waveTime arena 0
scoreboard players set #pause arena 0
execute positioned 7.75 201 3.75 run function arena:wave/spawn with storage arena:trial
tellraw @a ["Wave ",{"score":{"name":"#wave","objective":"arena"}},": ",{"nbt":"mob","storage":"arena:trial"}] 