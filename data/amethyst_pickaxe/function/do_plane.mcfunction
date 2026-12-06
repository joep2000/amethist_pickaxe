execute store result score @s apm_yaw run data get entity @s Rotation[0] 1
scoreboard players set @s apm_axis 0
execute if score @s apm_yaw matches -45..45 run scoreboard players set @s apm_axis 1
execute if score @s apm_yaw matches 135..180 run scoreboard players set @s apm_axis 1
execute if score @s apm_yaw matches -180..-135 run scoreboard players set @s apm_axis 1
playsound minecraft:block.amethyst_block.chime master @a[distance=..8] ~ ~ ~ 0.7 1.3
particle minecraft:witch ~ ~ ~ 0.9 0.9 0.9 0 25
particle minecraft:end_rod ~ ~ ~ 0.6 0.6 0.6 0.02 8
execute if score @s apm_axis matches 1 run function amethyst_pickaxe:plane_x
execute if score @s apm_axis matches ..0 run function amethyst_pickaxe:plane_z
