execute unless entity @a[name=Tester] run tellraw @s {"text":"Start the bot with node index.js and wait for Tester to join."}
execute unless entity @a[name=Tester] run return 0
kill @e[type=minecraft:zombie,tag=arena_trial]
gamemode survival Tester
tp Tester 3.5 201 4.5 -90 0
clear Tester
effect clear Tester
effect give Tester minecraft:instant_health 1 5 true
effect give Tester minecraft:saturation 1 10 true
item replace entity Tester weapon.mainhand with minecraft:iron_sword
summon minecraft:zombie 8.5 201 4.5 {Tags:["arena_trial"],IsBaby:0b,CanPickUpLoot:0b,PersistenceRequired:1b}
tellraw @a {"text":"Trial started. Start the 30-second timer."}
