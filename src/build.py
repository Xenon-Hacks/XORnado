"""build.py - builds the app page (desktop/dist/index.html) from template.html and data.json (Python 3, no packages needed).

    python build.py

template.html is the whole app: page, styles and code. data.json holds what it looks things up in: the title-screen seed tables, the Trainer ID tables,
the wild areas with their timings, the Teachy TV timings and the species list."""
import os
here = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(here, 'template.html'), encoding='utf-8').read(); d = open(os.path.join(here, 'data.json'), encoding='utf-8').read()
out = os.path.join(here, '..', 'desktop', 'dist', 'index.html'); open(out, 'w', encoding='utf-8', newline='\r\n').write(t.replace('/*DATA*/', 'const DATA = ' + d + ';')); print('written', os.path.normpath(out))      # Windows line ends, so the result is the same bytes on every system
