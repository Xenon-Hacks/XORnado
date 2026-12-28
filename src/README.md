# Source

- `template.html` is the whole app: page, styles and code, with a `/*DATA*/` mark where the data goes.
- `data.json` is that data: the title-screen seed tables, the Trainer ID tables, the wild areas and their timings, the Teachy TV timings and the species list.
- `build.py` puts the two together into `../desktop/dist/index.html`, the page the application shows. It needs Python 3 and nothing else.

```
python build.py
```

The result is byte for byte the `desktop/dist/index.html` in this repository.

The measurements in `data.json` (seeds, timings) were made for the Switch releases of the games. The tools they were made with are not part of this repository.
