execute if score @s apm_id matches ..0 run scoreboard players add #amethyst_pickaxe apm_id 1
execute if score @s apm_id matches ..0 run scoreboard players operation @s apm_id = #amethyst_pickaxe apm_id
scoreboard players operation @s aps_used = @s apu_used
