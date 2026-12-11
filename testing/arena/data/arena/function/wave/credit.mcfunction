execute if entity @s[name=Tester] if score #active arena matches 1 run scoreboard players add #kills arena 1
execute if entity @s[name=Tester] if score #active arena matches 1 run scoreboard players remove #left arena 1
advancement revoke @s only arena:wave_kill