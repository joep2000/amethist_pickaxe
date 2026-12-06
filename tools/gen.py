#!/usr/bin/env python3
"""Regenerates the generated parts of the Amethyst Pickaxe datapack.

Reads tools/pickaxe_blocks.json (a flat snapshot of the vanilla
`minecraft:mineable/pickaxe` block tag, extracted from the vanilla client
jar of the target Minecraft version) and writes:

  data/amethyst_pickaxe/tags/block/breakable.json
  data/amethyst_pickaxe/function/load.mcfunction
  data/amethyst_pickaxe/function/begin_hold.mcfunction
  data/amethyst_pickaxe/function/watch.mcfunction

Usage: python3 tools/gen.py  (run from the repository root)
"""
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")

# Blocks the pickaxe's plane may never break: containers (contents would be
# lost), obsidian/bedrock family and blocks whose state would be lost.
FORBIDDEN = {
    "minecraft:bedrock",
    "minecraft:obsidian",
    "minecraft:crying_obsidian",
    "minecraft:respawn_anchor",
    "minecraft:ender_chest",
    "minecraft:anvil",
    "minecraft:chipped_anvil",
    "minecraft:damaged_anvil",
    "minecraft:brewing_stand",
    "minecraft:crafter",
    "minecraft:dispenser",
    "minecraft:dropper",
    "minecraft:furnace",
    "minecraft:blast_furnace",
    "minecraft:smoker",
    "minecraft:hopper",
    "minecraft:enchanting_table",
    "minecraft:spawner",
    "minecraft:conduit",
} | {"minecraft:shulker_box", "minecraft:copper_chest"} | {f"minecraft:{c}_shulker_box" for c in [
    "black", "blue", "brown", "cyan", "gray", "green",
    "light_blue", "light_gray", "lime", "magenta", "orange", "pink",
    "purple", "red", "white", "yellow"]} | {
    f"minecraft:{v}_copper_chest" for v in [
        "exposed", "weathered", "oxidized",
        "waxed", "waxed_exposed", "waxed_weathered", "waxed_oxidized"]}


def main():
    with open(os.path.join(ROOT, "tools", "pickaxe_blocks.json")) as f:
        blocks = [b for b in json.load(f) if b not in FORBIDDEN]

    tag_dir = os.path.join(ROOT, "data", "amethyst_pickaxe", "tags", "block")
    os.makedirs(tag_dir, exist_ok=True)
    with open(os.path.join(tag_dir, "breakable.json"), "w") as f:
        json.dump({"replace": False, "values": blocks}, f, indent=2)
        f.write("\n")
    with open(os.path.join(tag_dir, "forbidden.json"), "w") as f:
        json.dump({"replace": False, "values": sorted(FORBIDDEN)}, f, indent=2)
        f.write("\n")

    fn = os.path.join(ROOT, "data", "amethyst_pickaxe", "function")
    os.makedirs(fn, exist_ok=True)

    def short(block):
        return block.split(":", 1)[1]

    with open(os.path.join(fn, "load.mcfunction"), "w") as f:
        f.write("scoreboard objectives add apm_ray dummy\n")
        f.write("scoreboard objectives add apm_yaw dummy\n")
        f.write("scoreboard objectives add apm_axis dummy\n")
        f.write("scoreboard objectives add apm_id dummy\n")
        for b in blocks:
            s = short(b)
            f.write(f"scoreboard objectives add apm_{s} minecraft.mined:{b.replace(':', '.')}\n")
            f.write(f"scoreboard objectives add aps_{s} dummy\n")

    with open(os.path.join(fn, "begin_hold.mcfunction"), "w") as f:
        f.write("execute if score @s apm_id matches ..0 run scoreboard players add #amethyst_pickaxe apm_id 1\n")
        f.write("execute if score @s apm_id matches ..0 run scoreboard players operation @s apm_id = #amethyst_pickaxe apm_id\n")
        for b in blocks:
            s = short(b)
            f.write(f"scoreboard players operation @s aps_{s} = @s apm_{s}\n")

    with open(os.path.join(fn, "watch.mcfunction"), "w") as f:
        for b in blocks:
            s = short(b)
            f.write(
                f"execute if score @s apm_{s} > @s aps_{s} "
                f"run function amethyst_pickaxe:on_break\n")
            f.write(f"scoreboard players operation @s aps_{s} = @s apm_{s}\n")

    print(f"generated for {len(blocks)} breakable blocks")


if __name__ == "__main__":
    main()
