scoreboard players set #active arena 0
tellraw @a ["ARENA ",{"nbt":"mob","storage":"arena:trial"}," ",{"nbt":"result","storage":"arena:trial"}," ",{"score":{"name":"#time","objective":"arena"}}," ",{"score":{"name":"#health","objective":"arena"}}]
kill @e[tag=arena_trial]
scoreboard players set #reset arena 1
