# mO2FLATTENER: user guide

Version 2.0.3. [Version française](GUIDE_UTILISATEUR.md)

mO2FLATTENER turns a Mod Organizer 2 instance into a real Skyrim SE/AE game folder. MO2's virtual file system does not work on a Mac, so the app copies the winning files into the target folder.

## What you need

- An Apple Silicon Mac with macOS 15 Sequoia or later.
- A Mod Organizer 2 instance, with its `mods` and `profiles` subfolders.
- A target folder: a copy of Skyrim Special Edition, ideally empty or a clean Stock Game.
- For the DXMT kit only: a CrossOver bottle.

## Install

1. Download the zip from the GitHub releases or Nexus Mods and unzip it.
2. Move `mO2FLATTENER.app` to the Applications folder.

## The window

![The main window](img/fenetre-en.png)

| Setting | Purpose |
| --- | --- |
| MO2 / MODS Folder | The instance root. |
| MO2 Profile | The first profile found is selected. |
| modlist.txt File | Filled from the profile; change it with "Browse". |
| Target Game Root | The folder where the game will be assembled. |
| Hardlinks | Off by default. Only useful outside APFS, when the instance and the target are on the same disk. |
| Stop on copy error | On by default. |
| Copy plugins.txt | On by default: set a folder or untick it. |
| Copy INIs | On by default: the profile's `skyrim.ini` and `skyrimprefs.ini`. |

The fields are not saved between launches; only the language is kept.

Choose the instance root, not its `mods` folder. With the `mods` folder the profile is still found, but the mods are not copied.

## Assemble

1. Choose the MO2 folder and check the profile.
2. Choose the target game root.
3. Set the folders for `plugins.txt` and the INI files, or untick those options.
4. Click "Start complete assembly" and follow the log. Progress also shows on the Dock icon.

![The log](img/journal-en.png)

### Who wins a conflict

A `STOCK GAME` folder (inside the instance or next to it) is taken first. Active mods come next in MO2 priority order (the lowest one in the list wins), then `overwrite`, which always has the last word. Names are compared ignoring case.

### What ends up in the folder

- The `Root` subfolder of Root Builder mods goes to the game root, everything else to `Data`.
- On APFS each file is cloned: the copy is instant and uses no extra space. Elsewhere the app makes a hard link if the option is ticked, otherwise a full copy.
- A file already at the same place is replaced; other files in the folder stay.
- Left out: `meta.ini`, `.pdb`, `.mohidden`, `.DS_Store`, `._` files, folders such as `fomod`, `docs`, `readme`, `optional` or `source`, and `.txt`, `.md` and `.html` files at the root of `Data`.

## Mac adaptation

You choose before the assembly:

- **Universal folder (Stock)**, the default: nothing is added or changed. The folder can be copied to Windows, CrossOver or Wine.
- **DXMT kit for a CrossOver bottle**: the game and the bottle are changed, and the folder works with that bottle. Without a bottle the kit is not offered.

![The preview of the fixes](img/adaptation-en.png)

| Fix | Effect |
| --- | --- |
| DXMT engine | Switches the bottle to DXMT (`cxbottle.conf`). |
| mDLSS bridge | Puts `d3d11.dll` next to `SkyrimSE.exe` for DLSS. The bridge comes from mORTEX, which must be installed. |
| SSE Display Tweaks | Sets three lines of its INI file. |
| Duplicate DLLs | Sets aside Terrain Helper, Inverse Square Lighting or EVLaS when Bottled Shaders is installed. |
| Shader compiler | Replaces Wine's with Microsoft's (.NET 8 in the bottle). |
| Wine DLLs | Sets the game's DLLs to `native,builtin`. |

The app neither downloads nor bundles Bottled Shaders. It looks for the archive (1.0.26 or later) in the MO2 and mABBAJACK downloads, and otherwise links to its Nexus page.

### Check and undo

![The Mac report](img/bilan-en.png)

- Original files are kept in `_MAC_BACKUP` at the game root. Do not delete that folder.
- The "Undo" and "Undo all" buttons are in the report, which stays until the next assembly or until you quit the app.
- A new assembly on the same folder first undoes the previous adaptation.
- Before copying an adapted folder elsewhere, use "Undo all".

## If something gets stuck

| Situation | What to do |
| --- | --- |
| MO2 folder or `modlist.txt` not found | Check the paths and the profile. |
| Missing `plugins.txt` or INI destination | Set a folder or untick the option. |
| Copy error | The log names the file. Fix the cause and start again. |
| You abort the assembly | The folder is left incomplete: run it again. Mac fixes cannot be interrupted. |
| Kit unavailable | No CrossOver bottle found, or the `mackit` tool is missing. |

## Language, updates, help

The Language menu offers Automatic, Français, English, Español and Italiano. Once a day the app checks for a newer version, shows its notes and offers to install it. "Check for updates…" does it on demand.

Help: [Skyrim Mac Toolkit Discord](https://discord.gg/jRS4rvynx6). Bugs: [GitHub Issues](https://github.com/starbudweiser/mO2FLATTENER/issues). MIT license, no warranty.
