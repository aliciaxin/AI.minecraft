tellraw @a[name=Tester] "ARENA_CANCEL"

kill @e[tag=arena_trial]
kill @e[type=minecraft:arrow,x=0,y=200,z=0,dx=12,dy=5,dz=8]
gamemode survival Tester
tp Tester 3.5 201 4.5 -90 0
clear Tester
effect clear Tester
effect give Tester minecraft:instant_health 1 5 true
effect give Tester minecraft:saturation 1 10 true
item replace entity Tester weapon.mainhand with minecraft:iron_sword
scoreboard players set Tester arenaDeaths 0
scoreboard players set #active arena 0
scoreboard players set #reset arena 0
scoreboard players set #time arena 0
scoreboard players set #kills arena 0

