<img src="icon/icon-192.png" width="96" alt="XORnado icon">

# XORnado

An all-in-one RNG tool for **Pokémon FireRed and LeafGreen**: on Nintendo Switch and Nintendo Switch 2 in their English, Spanish and French versions, and on Game Boy Advance, Nintendo DS and Nintendo 3DS with the English cartridges, version 1.0.

Tell it the Pokémon you want: its nature, its IVs, shiny or not. XORnado finds the moments to press, counts you in to each press with a countdown, and corrects its timer from what you actually got when a try misses.

Version 1.0.1

## Using it

Download **XORnado** from the [Releases](../../releases) page and run it. On Windows it is one file with no installer. It works offline, sends nothing anywhere, and does not connect to or change your console or your game.

The first time you start it, Windows may say it protected your PC, because the program is not signed: choose **More info**, then **Run anyway**.

There is also a **beta for Mac** (macOS 13.3 or newer), one file for Apple Silicon and one for Intel. Open the file and drag XORnado into Applications. The program isn’t signed, so macOS blocks it the first time: try to open it, then go to **System Settings > Privacy & Security**, click **Open Anyway** and enter your password.

For **Linux**, download `XORnado-Linux-x86_64.AppImage`. It is one file for 64-bit PCs with Ubuntu 22.04 or newer, or another system of that age. Allow it to run as a program (right-click it and open **Properties**, or `chmod +x XORnado-Linux-x86_64.AppImage`), then open it. If it says that FUSE is missing, start it from a terminal with `--appimage-extract-and-run` after its name.

A short introduction plays the first time you open it.

## What it does

- **Every title-screen seed** of both games on Switch: all 65,536 seeds can be reached in each game, and the app knows a way to each of them.
- **Targets:** starters, gift Pokémon, fossils, Game Corner prizes, legendary and other stationary Pokémon, and wild Pokémon with Sweet Scent in every area that was measured, with or without the Teachy TV.
- **Trainer ID and Secret ID (Switch):** start a new game with any TID (SID from video or from the timer), an exact TID (SID from video), or an exact TID and SID. For the last one, **Golden SID** lists the SIDs that make the best IVs of a nature shiny with your TID, for starters, gifts, prizes and standing legendaries. For an existing save on any of the consoles, the app finds the SID from one shiny Pokémon caught on it.
- **Game Boy Advance, Nintendo DS and Nintendo 3DS:** plans and timers for the original English cartridges, version 1.0. Not available there yet: Moltres, the roaming legendaries, Unown, the fossils in FireRed, the Teachy TV, and starting a new game with a chosen TID or SID.
- **Three versions of the games on Switch:** English, Spanish and French. Choose yours at the bottom of any screen. Not available for the Spanish and French versions yet: Moltres, wild Pokémon in Safari Zone Center, and finding the SID from a video.
- **Nine languages for the app itself:** English, Spanish, French, German, Italian, Brazilian Portuguese, Japanese, Korean and Simplified Chinese.
- **A timer for the presses that count:** the title screen, CONTINUE and the last press. Some targets have more timed presses: a wild Pokémon also has the menu presses for Sweet Scent, and using the Teachy TV adds its own.
- **Corrections after a miss:** type in the nature and stats of what you got, and the app works out how far off each press was and adjusts. For wild Pokémon it also looks at the average of your last tries, so a small miss that keeps repeating gets corrected too.

## What was tested

The timings were worked out for each version of the games and checked on real consoles: the English, Spanish and French versions of LeafGreen and FireRed on a Nintendo Switch, and the English version of LeafGreen on a Nintendo Switch 2. Not every target and area was played on a console. Finding a SID from a video clip was tested with LeafGreen on a Nintendo Switch 2 and on a Nintendo Switch, and with FireRed on a Nintendo Switch. On 28 new clips, the app’s count was exact 25 times and one frame off three times, so it also shows the two SIDs next to it. FireRed clips from a Nintendo Switch 2 and videos of the screen filmed with a phone haven’t been tested. The Game Boy Advance seeds and timings were checked in an emulator and on a New 3DS running the games through open_agb_firm. They haven’t been tried on a Game Boy Advance or a DS, and not every target and area was checked. The Linux version was tried on one PC with Ubuntu 24.04. The Mac beta passed automatic checks on Macs, but it hasn’t been used for a full run yet. Expect to need many tries for any single target: the last press has to land within a sixtieth of a second.

## Seed lists

The `seeds` folder holds the full title-screen seed lists for both games, in the layout that [Ten Lines](https://github.com/lincoln-lm/ten-lines) uses for its Switch lists. See `seeds/README.md`.

## How the seeds were found

[WRITEUP.md](WRITEUP.md) explains how the seeds were worked out, what was checked on real consoles, and what wasn't.

## Building from source

- `src` holds the app page: its template, the data it is built from, and a small build script that needs only Python 3. See `src/README.md`.
- `desktop` holds the application that shows that page, a Tauri 2 project that can also be built for phones. See `desktop/README.md`.

## Credits and licenses

XORnado's own code is under the [PolyForm Strict License 1.0.0](LICENSE). It is source available, not open source: the code is public so that anyone can read it and check what the app does. You may use XORnado for any noncommercial purpose, but you may not share copies of it or make changed versions of it.

**Videos, streams and articles are welcome, including ones that earn money.** As an extra permission on top of that license, you may use XORnado to make them, and show and talk about it in them. This doesn't allow selling XORnado, sharing copies of it or making changed versions of it.

The seed lists in the `seeds` folder are under the MIT license, see `seeds/LICENSE`. What XORnado uses from others keeps its own license: see `CREDITS.md`, `THIRD-PARTY-NOTICES.md` and `desktop/THIRD-PARTY-LICENSES.md`.

XORnado is a fan project. It is not affiliated with, endorsed or sponsored by Nintendo, GAME FREAK or The Pokémon Company. Pokémon and the names of the games and of the Pokémon are trademarks of their owners. XORnado contains no game code.
