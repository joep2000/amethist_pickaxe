execute unless entity @s[tag=amethyst_pickaxe_holding] run function amethyst_pickaxe:begin_hold
tag @s add amethyst_pickaxe_holding
scoreboard players set @s apm_ray 0
execute anchored eyes positioned ^ ^ ^0.25 run function amethyst_pickaxe:ray
function amethyst_pickaxe:watch
