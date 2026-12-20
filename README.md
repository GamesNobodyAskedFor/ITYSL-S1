# I Think You Should Leave — Season 1

An unofficial SNES homebrew game with 13 minigames, from the Turbo Team tryout to a police chase in a hot dog car. Written in C with PVSnesLib. Python generates the pixel art, music, and sound effects at build time.

## Play

Open the built cartridge in Mesen. Choose **Start New** to begin with Turbo Time, **Continue** to resume a campaign, or **Level Select** to replay an unlocked game. Use L and R to change pages. Each game shows its controls before play. Select leaves the current game.

The cartridge saves campaign progress, cleared levels, and personal bests in battery-backed SRAM. Start New keeps replay unlocks and scores.

## Build on macOS

Install Python 3, Make, GNU sed, and the macOS [PVSnesLib SDK](https://github.com/alekmaul/pvsneslib). The build script checks the Apple Silicon Homebrew path for GNU sed. On other setups put GNU sed first on your PATH.

Extract or symlink the SDK at `.snes-tools/pvsneslib` in the repository root. It should contain both `devkitsnes/` and `pvsneslib/`. The tools and compiled game are excluded from Git.

```sh
./build-season-1
```

The result is a 4 MiB LoROM cartridge at `build/I Think You Should Leave - Season 1.sfc`.

## Playtest

Place the Mesen application bundle at `.snes-tools/Mesen.app`. The runner expects its executable at `Contents/MacOS/Mesen` inside that bundle. Use a build with Lua scripting and test runner support.

```sh
python3 playtests/run.py hotdog
python3 playtests/run.py
```

The first command tests Hot Dog Car. The second runs the full suite. Both rebuild the game, run scripted controller routes in fresh emulator sessions, and print the location of screenshots and logs. See the [playtest guide](playtests/README.md) for winning routes, scoring, and save compatibility.

This is a fan project unaffiliated with the show, Netflix, or Nintendo.
