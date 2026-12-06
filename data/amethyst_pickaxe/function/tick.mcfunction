execute as @a[gamemode=!spectator] at @s if items entity @s weapon.mainhand *[minecraft:custom_data~{amethyst_pickaxe:true}] run function amethyst_pickaxe:hold
kill @e[type=minecraft:marker,tag=amethyst_pickaxe_target]
execute as @a[gamemode=!spectator,tag=amethyst_pickaxe_holding] at @s if items entity @s weapon.mainhand *[minecraft:custom_data~{amethyst_pickaxe:true}] run function amethyst_pickaxe:track
execute as @a[tag=amethyst_pickaxe_holding,gamemode=!spectator] at @s unless items entity @s weapon.mainhand *[minecraft:custom_data~{amethyst_pickaxe:true}] run tag @s remove amethyst_pickaxe_holding
