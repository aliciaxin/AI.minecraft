difficulty normal
gamerule doMobSpawning false
gamerule doMobLoot false
gamerule doImmediateRespawn true
gamerule keepInventory true
scoreboard objectives add arena dummy
scoreboard objectives add arenaDeaths deathCount
scoreboard players set #active arena 0
scoreboard players set #reset arena 0
kill @e[tag=arena_trial]
function arena:empty
