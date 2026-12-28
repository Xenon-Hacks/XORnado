# Computing the FireRed and LeafGreen title-screen seeds for Nintendo Switch

Numbers are as of December 27, 2026.

**Author:** Xenon-Hacks

**Applies to:** the English versions of Pokémon FireRed and LeafGreen on Nintendo Switch and Switch 2

## Summary

Pokémon FireRed and LeafGreen on Switch are the original GBA games running inside Nintendo's own emulator. The published Switch seed lists we could find cover only some settings.

We computed the seeds on a PC and checked them against real Switch consoles and the published seed lists. We now have a button timing for **every one of the 65,536 seeds, in both LeafGreen and FireRed**. The full lists are public at https://github.com/Xenon-Hacks/frlg-switch-seeds.

We then used those timings on a Switch 2 to get a chosen TID and SID and a shiny Modest Squirtle with six perfect IVs. Its nature, stats and shininess were all predicted before the run. Seven different shiny wild Mankey, each picked in the tool beforehand, were caught on the same console. On our Switch 1, planned targets have also come out exactly in both FireRed and LeafGreen.

## Background

The game picks its starting seed from a fast timer at the moment the title screen ends. That seed and the number of random draws after it decide a Pokémon's nature, IVs and personality value. Together with your TID and SID, they also decide whether it is shiny.

There are only 65,536 possible seeds. If you know which button press gives which seed, you can work out in advance what you will get.

Mono and Stereo give different seeds, and lists made on a GBA or another emulator don't carry over to the Switch.

## The idea

Our first approach was a formula to convert existing mGBA seeds to Switch seeds. It landed within 17 of the real seed about 90% of the time, which is close but not exact.

The better idea, in the author's words:

> "We should try running the game on our 7800X3D and basically have hundreds of instances of it running with different button combos to generate all possible seed combinations."

That leaves nothing to convert. The PC plays the same presses on the same frames and reads out the seed.

## What we did

1. **Compared the consoles.** We compared the seeds from our Switch 1 with those from our Switch 2. All eight title-screen lengths we could compare directly gave identical seeds, so both consoles can share one list.
2. **Ran the game on a PC.** We set it up so that the same presses on the same frames give the same seeds as our consoles. The rest of this write-up calls that setup the simulator.
3. **Made it faster.** Optimizing it raised the speed from about 65 to 565 frames per second per copy under the same load. The outputs we compared did not change.
4. **Collected the seeds.** Up to 15 copies ran at once, covering 14 combinations of sound, button mode and start button for each game. We ran each with the button tapped and held, then repeated the search on later title screens, and with a second button going down at different moments.
5. **Closed the last gaps by calculation.** Each title screen repeats the one before it with every seed moved by a fixed step (62,400 in LeafGreen, 34,368 in FireRed), plus a few ticks of jitter. That let us work out which frames of title screens 12 to 40 should give each missing seed and try only those. A 17-minute run found 19 of the last 20.
6. **Filled in the later title screens by calculation.** The same rule gave the entries we had not run for title screens 2 to 11: 502,127 of them. The 75,669 that overlap entries we had already collected all match. These calculated entries have not been tried on a console.
7. **Found seed 0000.** It had looked unreachable. Our tool recognised a seed by watching the stored value change, and on a fresh boot that value is already 0000. Checking the random number itself showed the game does seed with 0000.
8. **Searched the results.** An RTX 4090 searched 41,619 LeafGreen seeds, 4.3 million random draws deep each, in about 2 seconds.

## Results

### Seed coverage

| | LeafGreen | FireRed |
|---|---|---|
| Seeds with a known timing | **65,536 of 65,536** | **65,536 of 65,536** |
| Reached with one button, tapped or held | 65,378 | 65,346 |
| Need a second button pressed on an exact frame | 158 | 190 |

Letting the intro loop brings up another title screen with a new set of seeds. Title screens 1 to 11 are complete for every frame, setting and button, except ten single cells. Screens 12 to 40 have only a few rows each, for seeds that are hard to reach any other way, with waits of about 14 to 47 minutes. A seed can be reached in about 11 ways on average. The tool leaves out one group of timings (a second button held from before the title screen) and still reaches all 65,536 without them.

### Accuracy

| Checked against | Identical seeds |
|---|---|
| Published English Switch lists, LeafGreen (4 lists) | 9,750 of 9,752 |
| Published English Switch lists, FireRed (3 lists) | 6,933 of 6,933 |
| Our Switch 1 | 40 of 41 |
| Our Switch 2, Mono | 19 of 19 |
| Our Switch 2, Stereo | 10 of 11 |
| Our Switch 1, December 22 and 23: seed after a timed title press | identical in every clean run (over 40 runs) |

The Switch 1 mismatch is the right seed one frame away from where we logged it. The Switch 2 mismatch was a single-try reading that the Switch 1 later showed to be wrong. The two LeafGreen list differences are seeds the published list skips, A6A7 and 8456. Our Switch 1 gives both.

### Confirmed on a real console

All of these are on LeafGreen, on a Switch 2. A microcontroller acting as a wired controller made the presses.

| Target | Result |
|---|---|
| Shiny Lonely Bulbasaur, predicted in advance | Hit on the 5th try |
| A chosen TID, using a timing found on the PC | Hit on the 2nd full try |
| The chosen SID | Supported by two predicted shinies. Each is shiny only with this SID or one of seven neighbors |
| Shiny Modest Squirtle, 31 in all six IVs | Hit on the 4th run of about 35 minutes, and saved |
| Frame rate of the game | 60.000 frames a second, measured over 2,701 frames in 45 seconds with none missing |
| A wild plan with a wait of about 6 minutes, presses timed from the tool's countdowns | The Pokémon caught after it was at exactly the planned draw count, 30,016. The title press was one frame off, so the seed was different and the target did not come up |
| Shiny female level 10 Spearow, wild on Route 4 (Sweet Scent, no Teachy TV, party of 2, Button Mode L=A), picked in the tool and timed by its own countdowns | Shiny in 5 of 17 runs that used the correction described below. Not caught: species, sex, level and shininess were seen on screen, nature and stats were not read. Nothing saved |
| The same target, starting with no corrections | The tool's averaging rule found that correction from the results of 6 tries |
| Title press, after the frame rate fix | Gave the right seed in 15 of 28 runs. All 13 misses were exactly one frame off |
| Shiny Mankey, wild on Route 4, with and without the Teachy TV, each picked in the tool and timed by its own countdowns | Seven different shiny Mankey caught and saved on December 27, plus a second copy of one. The first four used corrections set by hand. For the fifth, the tool started with none and found both corrections from the results. The seventh, Adamant with IVs 25/31/28/26/30/26, came on the second run with no corrections set |

The Squirtle uses seed AF80 and draw 252,344, which gives personality value F9426F72. For example, TID 54321 with SID 16900 makes this same Squirtle shiny.

Of the last six rows, the first five are from December 26. The correction was CONTINUE one frame later and the last press one frame earlier, which makes up for 3 random numbers. The 17 runs leave out two 6-minute runs and one run spoiled by a late press. For the Mankey, nature and all six stats matched the tool on every one whose summary was read. Two went straight to the PC box and were not read.

One early Squirtle run produced the right Pokémon, but it wasn't shiny, because that save had a different SID.

### Confirmed on our Switch 1 (presses made by a script)

| Check | Result |
|---|---|
| Random numbers frame by frame, plain and with the Teachy TV open (520 frames) | Identical to the PC |
| Wild Sweet Scent Pokémon on Route 22, with and without the Teachy TV | Same Pokémon as the PC |
| Wild target by an earlier plan that timed only the title screen and the last press, with random timing error added by the script on the untimed steps | Hit on try 3 of 5 |
| Wild target after a one-minute wait on SWEET SCENT in the menu | 5 tries, all within 2 to 7 numbers of the target; the PC, replaying one of them with the planned last press, hits it exactly |
| New Game: SID from the TID and the time between two presses | Matched the tool's rule in 5 of 5 runs |
| LeafGreen gift Magikarp, the tool's own target | Exact hit |
| LeafGreen shiny Magikarp, picked by the tool for the save's TID and SID | Exact hit on the first try |
| FireRed gift Magikarp, the tool's own target | Exact hit on the first try, and again on a save made by walking to the salesman |
| FireRed Squirtle, the tool's own target | Exact hit on a save from a brand-new game played on the console |
| Finding a save's SID from a shiny | That shiny Magikarp's stats at levels 50 and 51 narrowed the SID to one, 61733, which is the save's real SID |
| Sweet Scent rule: a ten-letter nickname, level 10 or higher | A one-letter name, and level 9 on the Teachy TV route, each gave a different Pokémon, as the PC predicted |
| Wild shiny Mankey on Route 4 with the Teachy TV, save on Button Mode L=A | Exact hit with the corrected plan below. The earlier plan, played the same way, gave a different Pokémon. With the newer menu timing it hit again in all 3 runs where START opened the menu, with START pressed at a different moment each time. Not saved |
| Wild areas where somebody walks nearby (4 of the 27 we flagged) | The count keeps changing with the timing in all 4, as the PC predicted |

A script timed every press in these runs, so they show that the timings are right, not how often a person will hit them. Most used test saves set up to stand in the right spot. The two FireRed saves described as played or walked were made in the game.

An earlier set of 24 Magikarp tries had the right seed every time but never the exact Pokémon. That led us to the recap finding below. With the recap closed later, the same target came out exactly.

### Shown only in the simulator so far

- **Legendaries, fossils, prizes and the other gifts:** predicted shinies come out as called in both games. Of the gifts and stationary Pokémon, only Magikarp and the starters have been tried on a console.
- **Wild encounters with Sweet Scent, beyond the areas above:** the species, level, nature and personality value follow one rule in all 146 areas (not the Safari Zone), for the party we measured with. The IVs come out in one of three patterns. We measured 21,473 press timings across all 146 areas. The tool is certain of the IVs for about 71% of wild results and marks the rest.
- **Waiting instead of the Teachy TV:** on SWEET SCENT inside the Pokémon menu the game draws a steady 2 random numbers per frame, with no drift out to 11 minutes (grass, cave and water). So any wild target can be reached by waiting. On a console we have tried a one-minute wait on the Switch 1 and a wait of about 6 minutes on the Switch 2.
- **Teachy TV targets:** it uses 314 random draws per frame instead of 2, so one second replaces about 2.6 minutes of waiting. The rate is confirmed on the Switch 1. In the final simulator rounds, 50 of 50 predicted Pokémon hit.
- **Wild plans, played with every press exact, with the party we measured with:** 1,682 of 1,710 plans hit, across all 146 measured areas and all three button modes, with and without the Teachy TV. In at least 24 of the 28 misses the Pokémon is made one random number early or late. Moving CONTINUE by one frame fixes those 24 in the simulator. We have not tried that on a console.

## Other findings

- **Tapping and holding give different seeds.** The published Switch lists match a held button. Our early console tests used a tap, and their seeds differed from the held ones by 8 or 16. In the simulator, on 6 settings, a button held for up to 1.75 seconds gives the tap seed, 2.1 seconds or longer gives the held seed, and about 1.8 to 2.0 seconds is unreliable. The cutoff has not been tested on a console.
- **Long waits lose frames.** On the Switch 2, the game skipped about one frame every 11 minutes. That is enough to miss a target after a long wait.
- **The game runs at 60.000 frames a second on the Switch 2.** Our tool had counted with 60.031, which is about 11 frames off after 6 minutes. Both a video capture and the draw count after the 6-minute wait showed it. The correction is in version 0.9.0 of the tool. The public seed lists already assume 60.
- **Wild results on our Switch 2 save come out 3 random numbers past the plan.** With every press on time, the result was 3 numbers past the target on the one save tested. Four caught Pokémon showed exactly this.
- **The tool can find a steady offset from results.** For wild targets, version 0.9.0 averages the last 6 or more tries it can read and moves the timer only when the average is clearly off to one side. On the Switch 2, with exact presses, it found the full 3-number correction after 6 tries. With about 1 frame of random error added to the presses by the script, it found 2 of the 3 after 6 tries. It also corrects a small, steady miss on the Teachy TV after 6 tries. In a simulation of 80 players, it brought those who are always early or always late to about the same hit rate as players without that habit.
- **On the Switch 2, the Teachy TV runs 1 frame longer than the tool expected.** Two targets came up only with the Teachy TV closed 1 frame earlier than planned. The tool now closes it 1 frame earlier on the Switch 2, and a target then came up with no corrections set. This is not tested on gifts, and the Switch 1 timing is unchanged.
- **Background cries use random draws.** In places with wild Pokémon, each cry uses three. The seed decides when the first one plays, so it can be predicted.
- **The SID can be timed.** The game makes two random draws per frame during the introduction, so the SID follows from the TID and the time between confirming your name and the last button press of Oak's introduction. Any TID will do: with those two presses timed, the tool narrows the SID to seven candidates.
- **A one-frame press on the last help page changes the TID completely.** Choosing an exact TID takes several frame-exact presses. The tool offers four New Game methods: Any TID (SID from video), with no timed presses; Any TID (SID from timer), with two timed presses (OK on the name and the last B); Exact TID (SID from video), with six frame-exact presses; and Exact TID and SID, with seven frame-exact presses. Inside Exact TID and SID, a Golden SID option takes a TID and a nature and lists the eight SIDs that make that nature's best spread shiny on starters, gifts and stationary legendaries, quickest first. Only Timid, Modest, Docile and Calm have a spread with all 31s; the other natures use their best practical spread. The Golden SIDs are calculated and have not been tried on a console.
- **The SID can be read from the console's own video clip.** The player saves the Switch's 30-second clip of a new game and enters the TID from the Trainer Card, and the tool works out the SID from the time between the two presses. A clip can read one frame off, so the tool lists three SIDs as most likely, next and unlikely. The first shiny shows which one is right. We compared 20 clips the finished rule had not seen with a 60-pictures-a-second recording of the same runs, all with scripted presses: 17 were exact, 3 were one frame low and none were high. Ten were LeafGreen on a Switch 2 (8 exact) and ten were FireRed on a Switch 1 (9 exact). On LeafGreen on the Switch 2, TID 39366 and a clip of 1,571 frames gave SID 28800, and the shiny Lonely female Bulbasaur predicted from that SID appeared. On FireRed on the Switch 1, TID 10704 and the clip gave SID 55831, which is that game's SID. Not tested: LeafGreen clips on a Switch 1, FireRed clips on a Switch 2, and filming the screen with a phone.
- **Closing the recap too early changes the result.** After CONTINUE the game replays your last moves. In quiet spots, closing that recap within about half a second uses 31 extra random numbers, and within about a second uses 3. Later than that costs nothing. Where people or boulders move nearby, the number never settles. The tool now has you close the recap on a relaxed countdown. The Switch 1 showed the same pattern in both games.
- **New-game saves use 3 more random numbers than the other saves we checked.** The tool's starter timing already includes them.
- **CONTINUE counts sooner than you might think.** It is accepted from about 177 frames after the title press. The moment it is pressed changes the result, so the tool times it.
- **Button Mode changes wild plans.** With Button Mode on L=A or LR, the game uses a few more random numbers in the START menu than on Help, so the last press of a wild plan has to come 4 frames earlier. Mono or Stereo makes no difference to this. Before the fix, 2 of 24 wild plans hit in the simulator for an L=A save. The corrected plan then hit on the Switch 1, with a script making the presses.
- **Menu timing changes the result on wild targets.** In the simulator, with the menu presses made at a quick, untimed pace, the target came up in 5 of 36 runs on Help and 3 of 36 on L=A. Without the Teachy TV, timing only START gave 2 of 12, and timing START and DOWN gave 3 of 12. With it, they gave 1 of 12 and 2 of 12. With CONTINUE and the two A presses timed (on POKéMON and on the Pokémon that knows Sweet Scent), and START and DOWN pressed freely once the game lets you move, 144 of 144 simulator runs hit in 24 areas, and so did 3 of 3 scripted runs on the Switch 1. The tool gives those two A presses a countdown each. A few areas still need START timed.
- **The party changes a wild result.** In the simulator, with more Pokémon in the party, the game has used fewer random numbers by the time of the last press: in most areas about 1, 3, 5, 7 and 9 fewer for a party of 2, 3, 4, 5 and 6 than for a party of 1. Version 0.9.0 of the tool asks for the party size and moves the last press to match. In 252 simulator replays across seven areas, 244 gave exactly the right Pokémon and the other 8 were off by one number. The correction assumes the other Pokémon are around level 25 or higher, and does not cover the Safari Zone. It has been used on the Switch 2 with a party of 2, with several party sizes. On one save with a party of 2, the result was still 3 random numbers past the target with every press on time. On another save with a party of 3, the target came up with no corrections set.
- **Where you saved in the grass can shift a wild result by one random number.** In the simulator this showed in 5 of the 7 areas tested (Routes 1, 4 and 11, Viridian Forest and Mt. Moon) and not on Routes 3 and 22. The tool's normal corrections after a miss cover a shift of one.

## Limits

- A few seeds need a long wait at the title screen, and some need a second button on an exact frame.
- The moment you press CONTINUE shifts the result by one number per frame, so the tool times CONTINUE on every Pokémon timer, along with the title screen and the last press.
- Wild IVs are certain for about 71% of results. The tool marks the others.
- A wild result also depends on how many Pokémon are in the party. The correction for that is in version 0.9.0. It is checked in the simulator and has been used on one Switch 2.
- In 27 wild areas somebody walks or turns nearby, and the result there changes with the timing of every press.
- Wild targets need more timed presses than gifts and starters: two menu presses as well, in a few areas START too, and the Teachy TV adds its own.
- Most targets have only been checked in the simulator. No FireRed target has been tried on a Switch 2.
- Only the English versions were tested.
- Every console result here used automated presses: a microcontroller on the Switch 2 and a script on the Switch 1. Eight of the Switch 2 runs on December 26 had random timing error of about 1 frame added by the script, and none of those gave the shiny. On December 27, with the same kind of error, a shiny came on the fifth run.
- A known timing still needs frame-exact presses. One frame is about 1/60 of a second.

## What is and isn't released

**Released:** the seed lists for both games, at https://github.com/Xenon-Hacks/frlg-switch-seeds. They have been public since December 25, 2026 and were extended on December 26.

**Released:** the XORnado tool, version 0.9.0, at https://github.com/Xenon-Hacks/XORnado. It turns a chosen target into a timer. Its source code is public to read. It is source available under the PolyForm Strict License 1.0.0: noncommercial use is allowed, sharing or changing the code is not. The seed lists stay under the MIT licence.

**Not released:** the simulator and the game files. The tool doesn't need them.

## Credits

- **Xenon-Hacks:** the idea, the hardware, the direction of the project and the console testing.
- **Lincoln and the [Ten Lines](https://github.com/lincoln-lm/ten-lines) contributors:** the published seed lists that we checked our results against.
- **The pret team:** the [pokefirered](https://github.com/pret/pokefirered) decompilation, which documents how the game works.
- **[EonTimer](https://github.com/DasAmpharos/EonTimer) (DasAmpharos):** the model for the tool's timer, and its countdown sounds (MIT licence, included with the tool).
- **[PokeFinder](https://github.com/Admiral-Fish/PokeFinder) (Admiral-Fish) and [retailrng.com](https://retailrng.com):** earlier tools and guides that we learned from.

This is an independent fan project. It is not affiliated with or endorsed by Nintendo, Game Freak or The Pokémon Company.
