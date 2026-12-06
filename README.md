# Amethyst Pickaxe (datapack)

Een Minecraft **Java Edition 26.2** datapack (Paper 26.2 getest, ook compatibel met nieuwere versies) dat de **Amethyst Pickaxe** toevoegt: een netherite pickaxe die bij het mijnen automatisch een **3x3 verticale vlak** rond het gehakte blok weghaalt.

## Wat doet de pickaxe?

- Je haalt 1 blok weg met de pickaxe; de 8 blokken eromheen (in een verticaal 3x3-vlak, het middenblok niet meegerekend) worden automatisch meegehakt, inclusief drops.
- Het vlak is **altijd verticaal**, ook als je recht omhoog of omlaag hakt. De oriëntatie volgt je kijkrichting: kijk je noord/zuid, dan ligt het vlak in het x-y-vlak; kijk je oost/west, dan in het z-y-vlak.
- Gebruikt de enchantments op de pickaxe voor de extra blokken: **Fortune III** of **Silk Touch** werken dus op het hele vlak, plus Efficiency V, Unbreaking III en Mending.
- breekt **alleen materiaal-blokken** (alles wat pickaxe-mineable is), behalve een blokkeerlijst:
  - **geen obsidiaan, bedrock of crying obsidiaan**
  - geen containers e.d. waar inhoud in zit of die te waardevel zijn: (koperen) chests, shulker boxes, furnaces, hoppers, dispensers, droppers, brewing stands, spawners, crafting-machines, anvils, ender chests, respawn anchors, conduits, enchanting tables, enz. (volledige lijst: `data/amethyst_pickaxe/tags/block/forbidden.json`)

## Recepten

Beide varianten gebruiken: 2x amethyst shard, 1x netherite ingot, 2x stick + een keuzegoes onderaan:

```
A N A
  S  
G S G
```

- `A` = amethyst shard, `N` = netherite ingot, `S` = stick
- **Fortune III**: `G` = diamond
- **Silk Touch**: `G` = emerald

De recepten verschijnen in je recipe book zodra je een amethyst shard én netherite ingot in je inventory hebt. Durability is die van een normale netherite pickaxe (2031).

## Installatie

1. Kopieer deze repo-map (of een zip van de inhoud, zonder `.git` en `tools/`) naar `world/datapacks/` op je server.
2. Herstart de server (of `/reload`; na een **update** van de pack altijd even herstarten of `function amethyst_pickaxe:load` draaien, want `/reload` maakt geen nieuwe scoreboard-objectives aan).
3. Check met `/datapack list` dat `file/amethyst_pickaxe (world)` aan staat.

## Hoe het werkt (technisch)

- Elke speler met de pickaxe in de hand wordt elke tick gevolgd: een raycast markeert het blok waar je naar kijkt (marker entity), en per blok-stat (`minecraft.mined:<blok>`) wordt gedetecteerd wanneer je iets hakt.
- Bij een hak-trigger wordt het 3x3-vlak rond het markeerblok gebroken met `loot spawn ... mine ... mainhand`, zodat fortune/silk op de drops werken.
- Voor alle 467 breekbare blokken (de volledige `minecraft:mineable/pickaxe` tag van 26.2, min de blokkeerlijst) worden scoreboard-objectives gegenereerd.

### Bestanden die gegenereerd zijn

`tools/gen.py` genereert (samen met `tools/pickaxe_blocks.json`, een snapshot van de 26.2 pickaxe-tag):

- `data/amethyst_pickaxe/tags/block/breakable.json` / `forbidden.json`
- `data/amethyst_pickaxe/function/load.mcfunction`
- `data/amethyst_pickaxe/function/begin_hold.mcfunction`
- `data/amethyst_pickaxe/function/watch.mcfunction`

Draai `python3 tools/gen.py` vanuit de repo-root om ze te regenereren, bijvoorbeeld bij een update naar Minecraft 26.3 (ververs dan ook `tools/pickaxe_blocks.json` met de nieuwe tag-lijst).

## Beperkingen / keuzes

- De **duurzaamheid** gaat alleen omlaag via het blok dat je zelf haakt (vanilla gedrag); de 8 extra blokken kosten geen extra durability (Mending compenseert het grootste deel toch).
- De extra blokken geven **geen XP** (ervaring valt in Minecraft alleen bij het blok dat de speler zelf hakt).
- Je kunt zelf nog steeds obsidiaan/bedrock direct haken met de pickaxe; de datapack kan vanille-gedrag niet blokkeren — het **vlak** slaat ze altijd over.
- Bij twee spelers die op precies hetzelfde moment in elkaars buurt haken, kan het vlak zeldzaam op de verkeerde speler gericht zijn (het vlak blijft dan gewoon 3x3, alleen het middelpunt wijkt af).
