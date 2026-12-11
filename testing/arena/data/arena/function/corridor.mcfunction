execute if score #active arena matches 1 run return 0
function arena:empty
# Three blocks wide
fill 1 201 1 11 204 2 minecraft:stone_bricks
fill 1 201 6 11 204 7 minecraft:stone_bricks
data modify storage arena:trial room set value "corridor"
