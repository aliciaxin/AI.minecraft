scoreboard players set #active arena 0
$tellraw @a ["ARENA_WAVES ",{"nbt":"mob","storage":"arena:trial"}," ",{"nbt":"room","storage":"arena:trial"}," $(result) ",{"score":{"name":"#time","objective":"arena"}}," ",{"score":{"name":"#kills","objective":"arena"}}]
kill @e[tag=arena_trial]
scoreboard players set #reset arena 1