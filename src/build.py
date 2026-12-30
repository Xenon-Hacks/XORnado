"""build.py - builds the app page (desktop/dist/index.html) from template.html, data.json and langs.json (Python 3, no packages needed).

    python build.py

template.html is the whole app: page, styles and code. data.json holds what it looks things up in: the title-screen seed tables, the Trainer ID tables,
the wild areas with their timings, the Teachy TV timings and the species list. langs.json holds its texts in every language."""
import os
here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, 'template.html'), encoding='utf-8').read(); d, w = (open(os.path.join(here, f), encoding='utf-8').read() for f in ('data.json', 'langs.json'))
out = os.path.join(here, '..', 'desktop', 'dist', 'index.html'); open(out, 'w', encoding='utf-8', newline='\r\n').write(t.replace('/*DATA*/', '\n'.join('<script type="application/json" class="data">' + d[a:a + 200000] + '</script>' for a in range(0, len(d), 200000))).replace('/*LANGS*/', 'const LANGS = ' + w + ';')); print('written', os.path.normpath(out))      # Windows line ends, so the result is the same bytes on every system
