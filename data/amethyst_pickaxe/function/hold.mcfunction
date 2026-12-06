execute unless entity @s[tag=amethyst_pickaxe_holding] run function amethyst_pickaxe:begin_hold
tag @s add amethyst_pickaxe_holding
execute if score @s apu_used > @s aps_used run function amethyst_pickaxe:on_break
scoreboard players operation @s aps_used = @s apu_used
