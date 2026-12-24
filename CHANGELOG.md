# Changelog

## 1.2.0 (2026-12-24)

**Requires Sophisticated Core Legacy 1.3.0 or later.**

- **Pale oak and poplar** barrels, limited barrels, chests and double chests. They show up when a mod adds those planks, like Tricky Trials Backport and Game Drops Backport.
- Fixed upside-down lids on mangrove, cherry and bamboo barrels.

## 1.1.1 (2026-11-17)

- Fixed netherite storages made on Trails & Tales Backport's smithing table (and shift-clicked off Nether Update Backport's) keeping a leftover tag and, for shulker boxes and packed storages, the diamond tier's slots. They now grow to the netherite tier on their first tick in your inventory or when placed.

## 1.1.0 (2026-11-12)

**Requires Sophisticated Core Legacy 1.2.0 or later.**

- **Settings screen:** this mod's settings are in Sophisticated Core's settings screen (Config button in Mods). The .cfg file doesn't change.
- **Mangrove, cherry and bamboo** barrels, limited barrels and chests (double chests too), with the original 1.20's art, when a mod adds those woods. Crafted from that wood's planks and slabs, like the other woods.
- Crimson and warped storages also show with mods whose planks Core didn't know before.
- **Smithing table:** where a mod adds a smithing table that does netherite upgrades, diamond storages become netherite ones on it, as in the original. They keep their NBT, and a shulker box's or packed storage's slots grow to the netherite tier. The crafting recipe still works.
- Fixed stairs and some plants (glow lichen, azalea) counting as barrel materials. Only full blocks and glass count, as in the original.
- Wood names in more languages.
- Large barrels, chests and shulker boxes scroll their rows when the screen is taller than the window (from Core's fix; needs that Core).

## 1.0.3 (2026-10-30)

- Fixed a piston in a crafting grid breaking crafting: the barrel material recipe threw on it, so with a piston in a backpack's crafting upgrade the backpack wouldn't open (in hand or placed). Any block item whose damage value isn't one of its block's states is now simply not a barrel material.

## 1.0.2 (2026-10-24)

- Fixed a newly placed barrel showing as acacia until it was right-clicked, with Fancy Block Particles' place animation (which swaps the block out and back) or a renderer like Celeritas. The barrel now keeps its wood, colours and materials through the swap and is redrawn as soon as it knows them.
- Fixed a barrel carried with Carry On showing as acacia. It now shows its own wood, colours and materials in your hands.

## 1.0.1 (2026-10-22)

- Fixed the game freezing while loading with VintageFix (or any mod that bakes models only when first needed). Each barrel and limited barrel now has one block model instead of one per state (about 12,000 each), which also makes loading faster without VintageFix.

## 1.0.0 (2026-10-21)

First release of Sophisticated Storage Legacy, an unofficial 1.12.2 port of P3pp3rF1y's Sophisticated Storage (GPLv3, `1.18.x` branch at `891b0d9`, version 0.9.8; double chests, barrel materials, the decoration table, Storage I/O blocks and the newer upgrades from the `1.20.x` branch at `a41c806`, version 1.3.5, also GPLv3).

**Requires Sophisticated Core Legacy 1.1.0 or later** and Forge 14.23.5.2847 or later. Optional: JEI/HEI.

Contents:
- **Barrels, chests and shulker boxes** in the six 1.12 woods, dyeable on two colours, flat-top barrels. Five tiers: wood, iron, gold, diamond and Nether Star. Upgrade in place with tier upgrade items, through a controller, or by crafting.
- **Compat tiers and woods** (from the original): a **copper** tier when a mod adds copper (any `ingotCopper`), a **netherite** tier beside the Nether Star when a mod adds netherite (Future MC, Nether Backport and others), and **crimson and warped** storages when a Nether backport adds those woods. Without such a mod they stay out of creative, JEI and recipes.
- **Barrel materials** (from the original): give barrels and limited barrels the look of other blocks, part by part (core and trim of the top, sides and bottom, and the rings of a limited barrel's front). Put blocks around a barrel in a crafting grid, or use the new **decoration table** (blocks, dyes and a colour picker, with a turning preview) and the **paintbrush**, which applies a stored decoration to placed storages or a whole controller network.
- **Storage I/O, Input and Output** blocks: pipe into and out of a controller's whole network, both ways, insert only or extract only.
- **More upgrades:** stack upgrade tier 5 and omega, stack downgrades I to III, and the infinity upgrades (admin and survival, creative only).
- **Smoking, blasting and stonecutter upgrades** (from the original), with auto-smoking and auto-blasting: listed and craftable when a mod adds a smoker, blast furnace or stonecutter (Future MC, VillagerBackport and others). They share the cooking upgrade limit with smelting (one per storage by default).
- **Upgrades on the front:** right-click a storage's front (or a controller) with an upgrade to install it; sneak to install as many as fit.
- **Shulker boxes:** right-click in an inventory to stash items into a carried shulker box, or carried items into one in a slot. A vanilla shulker box or chest with a redstone torch crafts into ours (keeping a shulker box's colour and items).
- **Double chests:** two matching chests side by side join into one with twice the slots (sneak to place a chest next to another without joining, or sneak on a chest's side to join that one). Upgrade both halves at once with two tier upgrades, pack the whole double chest into one item, turn a vanilla double chest into one with the basic tier upgrade, and show the display items on the front or either end.
- **Limited barrels** (1 to 4 big slots) with front display, click-to-deposit and take, counts and fill levels ("∞" for an endless slot).
- **Upgrades:** everything from Core (pickup, filter, magnet, feeding, compacting, void, smelting, auto-smelting, crafting, jukebox, pump, XP pump, stack upgrades), plus the **hopper** and advanced hopper, and the **compression** upgrade.
- **Controller and storage link:** one network inventory for pipes, hoppers and hand deposit; link distant storages with the storage tool.
- **Storage tool** (link, lock, display toggles), **packing tape** (move a full storage), locking and memory slots, the item display on barrel fronts.
- **Config with the original's options:** slots per storage and tier, limited barrel multipliers, upgrade limits per storage (two stack upgrades, one furnace and one jukebox by default), break guard for storages that would spill too many items, shulker box disallowed items, non-stackable items, "void anything", hiding tinted variants in JEI.
- **JEI:** every variant listed, dye, flat-top and tier upgrade examples, the controller recipe with every storage, and the crafting upgrade as a catalyst.
- Shift tooltip showing the contents of shulker boxes and packed storages.

Differences from the original:
- The top tier is the Nether Star; netherite is a second top tier only when a mod adds netherite, and copper, crimson and warped need mods too. Netherite storages are crafted from a diamond storage and an ingot (1.12 has no smithing table).
- Stack upgrade tier 5 can also be made with obsidian and a Nether Star (netherite in the original).
- The infinity upgrade's empty slots take items from anyone, pipes included (the original lets only players with the permission fill them).
- The decoration table's colour picker is written new for 1.12.
- A limited barrel's count sits in front of a block shown in its slot (the original leaves it behind, where the block's edge covers the top of the digits).
- The smoking, blasting and stonecutter upgrades need a mod that adds a smoker, blast furnace or stonecutter. 1.12 has no smoking or blasting recipes, so smoking takes whatever smelts into food and blasting ores and whatever smelts into an ingot or gem, plus Future MC's own lists; the stonecutter shows VillagerBackport's and Future MC's cuts. The blasting upgrade's recipe from a smelting upgrade uses stone where the original has smooth stone.
- Packing tape keeps the contents in the item instead of in world data.
- Sorting keeps a barrel's displayed items (the display follows its items).
- The basic compacting upgrade also compacts NoTreePunching rocks into their cobblestones and sandstone (`upgrades.alwaysCompactedItems`).
- With an upgrade tab open, shift-clicked items go to the storage first and into the tab only once it's full, as the current original does (a setting switches it).
- Middle click (the "Sort Storage" key) over a storage's slots sorts it, as in the original; it's a rebindable key here.

Notes for pack makers:
- A storage keeps the slot counts it was first used with, so slot-count config changes only apply to storages used for the first time afterwards (the original works the same way).
- Forge never updates existing config files when a default changes, so check `config/sstoragelegacy.cfg` if you used a pre-release build.
