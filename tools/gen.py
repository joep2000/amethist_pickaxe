#!/usr/bin/env python3
"""Regenerates the block tags of the Amethyst Pickaxe datapack.

Reads tools/pickaxe_blocks.json (a flat snapshot of the vanilla
`minecraft:mineable/pickaxe` block tag, extracted from the vanilla client
jar of the target Minecraft version) and writes:

  data/amethyst_pickaxe/tags/block/breakable.json
  data/amethyst_pickaxe/tags/block/forbidden.json

Break detection uses the single `minecraft.used:minecraft.netherite_pickaxe`
statistic, so no per-block objectives are generated.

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
    "minecraft:shulker_box",
    "minecraft:copper_chest",
} | {f"minecraft:{c}_shulker_box" for c in [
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

    print(f"generated tags for {len(blocks)} breakable blocks")


if __name__ == "__main__":
    main()
