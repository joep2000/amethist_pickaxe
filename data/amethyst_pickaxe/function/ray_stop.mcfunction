execute align xyz if block ~ ~ ~ #amethyst_pickaxe:breakable run summon minecraft:marker ~.5 ~.5 ~.5 {Tags:["amethyst_pickaxe_target"]}
execute align xyz if block ~ ~ ~ #amethyst_pickaxe:breakable run scoreboard players operation @e[type=minecraft:marker,tag=amethyst_pickaxe_target,limit=1,sort=nearest,distance=..1] apm_id = @s apm_id
