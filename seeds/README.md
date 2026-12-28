# Seed lists

Every title-screen seed XORnado knows for the Switch releases of FireRed and LeafGreen (English).

The seed is fixed by the frame on which the title screen is left, by the Sound and Button Mode saved in the game, by the button used (A, START or L), and by whether that button is tapped or held.

## Files

`<game>-title<NN>-<tap|held>.csv` and the same name with `.bin`

- **game**: `firered` or `leafgreen`.
- **title NN**: which showing of the title screen. If you leave it alone, the intro and the title screen repeat; 01 is the first time the title screen comes up.
- **tap / held**: a short tap gives a different seed from a press that is held down. The lists published by Ten Lines for the Switch are the held ones, and `*-title01-held` matches them where they overlap.

The CSV files use the layout of the Ten Lines Switch sheets: two header rows, then one row per frame with `Seed index`, `Seed Time (1/16) GBA Frames` and one seed for each of the fourteen settings (Sound / Button Mode / button). An empty cell means that setting was not measured on that frame.

`Seed Time` is XORnado's frame count put into the sheet's unit, lined up with the first row of the published LeafGreen sheet. It is computed, not measured, so it can differ from a measured time by a few units.

The `.bin` files hold the same rows in the binary form Ten Lines builds from such a sheet: a 4-byte row count, one 2-byte time per row, then for each setting its name (for example `stereo_h_a`) ending in a zero byte, a 4-byte count and one 3-byte seed per row, where `0x10000` stands for an empty cell. All numbers are little-endian.

`second-button-ways.csv` lists the extra seeds that need a second, exactly timed B press on the title screen. Fewer than one seed in a hundred needs one.

## Counts

- FireRed: 65,536 of 65,536 seeds have at least one way listed here.
- LeafGreen: 65,536 of 65,536 seeds have at least one way listed here.
- 151 tables, 107,670 rows in all.

## License

The files in this folder are under the MIT license, see `LICENSE` beside this file. The rest of the repository has its own license.
