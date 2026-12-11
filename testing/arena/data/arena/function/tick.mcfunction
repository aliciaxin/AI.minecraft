# must wait for Tester to respawn before resetting.
execute if score #reset arena matches 1 if entity @e[type=player,name=Tester] run function 

arena:reset
execute unless score #active arena matches 1 run return 0
execute unless entity @a[name=Tester] run return run function arena:reset
scoreboard players add #time arena 1
execute if score Tester arenaDeaths matches 1.. run return run function arena:wave/finish {result:"loss"}
execute if score #left arena matches 0 if score #wave arena matches 10.. run return run function arena:wave/finish {result:"win"}
execute if score #left arena matches 0 run scoreboard players add #pause arena 1
execute if score #pause arena matches 25.. run function arena:wave/next
execute if score #left arena matches 1.. run scoreboard players add #waveTime arena 1
execute if score #left arena matches 1.. if score #waveTime arena matches 1200.. run function arena:wave/finish {result:"timeout"}
