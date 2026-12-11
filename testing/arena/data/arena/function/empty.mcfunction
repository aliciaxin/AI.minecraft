execute if score #active arena matches 1 run return 0
# Keeps the room dark so spiders are hostile
fill 0 200 0 12 205 8 minecraft:stone hollow
setblock 3 200 4 minecraft:blue_concrete
setblock 8 200 4 minecraft:red_concrete
data modify storage arena:trial room set value "empty"
