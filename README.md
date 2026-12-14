> [!IMPORTANT]
> **This is an unofficial Minecraft 26.3 (Fabric / Create Fly) port, made with AI.**
> The porting work was done by **Claude**, an AI model by
> Anthropic, directed by the owner of this repository. Treat the code as AI-written: it has not
> had a line-by-line human review.
>
> It is not made or endorsed by the original author. Please report problems with this port here, not to them.
>
> - **Started from:** the Create: Stones and Create: Renewable Netherite datapacks by dedouwe26 / 0xDED
> - **Changes:** turned into Fabric 26.3 mods for Create Fly
> - **Testing:** the owner has tried the recipes in game
> - **Art:** no textures in this port.
> - **License:** MIT as listed on Modrinth; the original repository has no license file
> - **Modified:** December 2026

# Create: Stones and Create: Renewable Netherite, unofficial 26.3 port

Unofficial ports to Minecraft 26.3 Fabric and [Create Fly](https://github.com/ZurrTum/Create-Fly) 26.3-6.0.9-3 of two
datapacks by dedouwe26 / 0xDED:

- [Create: Stones](https://modrinth.com/mod/create-stones): more stones renewable or craftable.
- [Create: Renewable Netherite](https://modrinth.com/mod/create-renewable-netherite): renewable ancient debris.

Ported from 2.0.1, the `forge` branch of https://github.com/dedouwe26/Minecraft-Datapacks (1.21.1), on 2026-12-12.

## Use

Needs Create Fly and Fabric API. Run `python build.py`, then put either

- the `.jar` from `build/` in `mods`, or
- the `.zip` from `build/` in a world's `datapacks` folder.

Use one of the two, not both.

## Changes from the original

- Recipes rewritten for 26.3 and Create Fly formats; fluid amounts are droplets (mB x 81).
- The dirt recipe's result was written as `item` instead of `id`; fixed.
- New `pack.mcmeta` format numbers and a `fabric.mod.json`.
- The other packs in the upstream repository are not included.

## License

Both projects are listed as MIT on Modrinth. The upstream repository has no license file, so `LICENSE` here is the
standard MIT text with the authors named by us.
