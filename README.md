# NexusStorage

Colour-linked **Quantum Chests**, **Turbo Hoppers**, **Auto Fabricators** and a beam-free **Stasis Beacon** for Paper servers. No client mods needed: everything is a vanilla block with a custom look from a resource pack that is bundled inside the plugin.

## Features

- **Quantum Chest** - three coloured pads on top form a code. Every chest with the same code shares one 27-slot inventory (16 colours per pad = 4,096 codes). Optional private mode. Shows its most common item on the front.
- **Turbo Hopper** (tiers I, II, III) - faster than vanilla (5, 10 and 40 items per second against 2.5), with a whitelist/blacklist filter. Picks up dropped items like a vanilla hopper.
- **Auto Fabricator** - set a 3x3 recipe in the normal crafting window; it crafts from the container above into the container below.
- **Stasis Beacon** - a beacon with vanilla pyramid levels, effects, range and duration, but no beam and no need for open sky.
- **Calibrator** - left-click any NexusStorage block to open its panel.
- Menus are a centred chest GUI that updates in place. Vanilla chests, barrels and hoppers are never touched.

## Requirements

Paper (or a Paper fork) 1.21.4 or newer. Built against the 1.21.8 API, Java 21.

## Crafting

| Item | Recipe |
| --- | --- |
| Quantum Chest | Obsidian ring, Eye of Ender on top, Barrel in the centre |
| Turbo Hopper I | Gold ingots and redstone around a Hopper |
| Turbo Hopper II | Diamonds and redstone blocks around a Turbo Hopper I |
| Turbo Hopper III | Netherite ingots and redstone blocks around a Turbo Hopper II |
| Auto Fabricator | Iron, redstone, Crafting Table, Dropper |
| Stasis Beacon | Vanilla Beacon + Eye of Ender (shapeless) |
| Calibrator | Iron ingots and a stick |

## Usage

- **Quantum Chest:** sneak + right-click with an empty hand (or use the Calibrator) for the colour menu. Right-click a dye on a pad to recolour it. Right-click a diamond to toggle private.
- **Turbo Hopper:** sneak + right-click with an empty hand, or the Calibrator, for the filter.
- **Auto Fabricator:** right-click and place one copy of each ingredient in the grid. Close to save.
- **Stasis Beacon:** right-click, pick an effect and pay one ingot or gem as in vanilla.
- No sneaking available (for example on mobile)? Look at a block and run `/nexus panel`.

## Commands and permissions

| Command | Permission | Default |
| --- | --- | --- |
| `/nexus panel` | `nexusstorage.panel` | everyone |
| `/nexus give <player> <ender\|hopper1\|hopper2\|hopper3\|crafter\|calibrator\|beacon> [amount]` | `nexusstorage.admin` | op |

| Permission | Allows | Default |
| --- | --- | --- |
| `nexusstorage.use` | Open and use the blocks | everyone |
| `nexusstorage.place` | Place the blocks | everyone |
| `nexusstorage.craft` | Craft the items | everyone |
| `nexusstorage.calibrator` | Use the Calibrator | everyone |
| `nexusstorage.panel` | `/nexus panel` | everyone |
| `nexusstorage.private` | Make a Quantum Chest private | everyone |
| `nexusstorage.bypass` | Open other players' private chests | op |
| `nexusstorage.admin` | `/nexus give` | op |
| `nexusstorage.*` | Everything above | op |

## Resource pack

The textures are inside the jar. On every start the plugin writes `plugins/NexusStorage/NexusStorage-ResourcePack.zip`. Pick one way to use it:

1. **Let the plugin do it.** In `config.yml` set `resource-pack.host.enabled: true`, open the port (default 8123) and set `resource-pack.public-url` to `http://YOUR-ADDRESS:8123/NexusStorage-ResourcePack.zip`. Players get the pack when they join.
2. **Merge it** into your own server pack.
3. **Host the zip yourself** and use `server.properties` as normal.

Without the pack the blocks still work, they just look like their vanilla base blocks (ender chest, hopper, sea lantern, knowledge book).

## Notes

- Data is kept in `plugins/NexusStorage/` (`storage-blocks.yml`, `storage-inventories.yml`) and saved every few seconds when something changed.
- Bedrock players using Geyser see the menus as normal chest screens.
- Status: first release, compiled and unit-tested in CI. Please report problems with your server version.

## Building

```
gradle clean build
```

The jar is written to `build/libs/NexusStorage-<version>.jar`. `tools/make_pack.py` regenerates the pack art (needs Pillow); the output is already included under `src/main/resources/pack`.
