# SteadyBars

Stamina and eitr bars next to the health bar, in the same style, always on screen. The game's own bars under your character still work as always.

| Before | After |
|---|---|
| ![Before](docs/before.png) | ![After](docs/after.png) |

- Stamina goes right of the health bar, eitr after it. Each bar grows with your max like the health bar does, and the number is your current value.
- Under each bar there is an icon like the health one: the Run skill icon for stamina and the Elemental Magic one for eitr.
- The eitr bar only shows when your max eitr is above 0, so you don't see it until you eat eitr food.
- The guardian power icon moves right to make room.

## Using ExtraSlots?

ExtraSlots puts its ammo, quick and food slots right of the health bar. SteadyBars moves them right just enough to clear the new bars, so you don't have to edit the ExtraSlots config. Slots you already moved out of the way stay where they are. To stop it, set `MoveExtraSlots` to false.

## Install

You need [BepInExPack Valheim](https://thunderstore.io/c/valheim/p/denikson/BepInExPack_Valheim/). If you already play with mods from r2modman or Thunderstore Mod Manager you have it. Only in your game, nothing on the server.

Download `SteadyBars-<version>.zip` from [Releases](../../releases), then:

- **r2modman / Thunderstore Mod Manager:** Settings > Import local mod, pick the zip.
- **Manual:** copy `plugins/SteadyBars.dll` from the zip into `BepInEx/plugins` of your Valheim folder.

## Configuration

File: `BepInEx/config/rkmax.steadybars.cfg`. Changes apply next time you log in.

- `ShowStamina` (true): adds the stamina bar.
- `ShowEitr` (true): adds the eitr bar.
- `MoveExtraSlots` (true): moves the ExtraSlots ammo, quick and food slots right when the bars would cover them. Does nothing without ExtraSlots.

## Development

Build and copy the DLL to your game (close the game first):

```sh
dotnet build src/SteadyBars -c Release -p:Deploy=true
```

It copies `SteadyBars.dll` to `BepInEx/plugins` of the default Steam install. Valheim installed somewhere else: add `-p:ValheimDir=<path to Valheim>`. `scripts/package.sh` needs bash (Linux, macOS or WSL).

### Release

Releases are built local because the build needs Valheim's assemblies. The version is `Version` in `src/SteadyBars/Plugin.cs`. Bump it, add a `CHANGELOG.md` entry, then:

```sh
./scripts/package.sh                      # -> dist/SteadyBars-<version>.zip
gh release create v<version> dist/SteadyBars-<version>.zip --generate-notes
```

## More mods

Part of [NO fun mods](https://rkmax.github.io/valheim-no-fun-mods/), the index of my Valheim mods: each one removes something the game makes you suffer.

## Credits

Original mod: made from scratch, not based on or inspired by any other mod. It only moves the slots of [ExtraSlots](https://thunderstore.io/c/valheim/p/shudnal/ExtraSlots/) by shudnal out of the way; no code comes from ExtraSlots.

## License

[MIT](LICENSE)
