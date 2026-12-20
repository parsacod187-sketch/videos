**VERALTET seit 2026-12-20: neue Videos immer mit `engine2/` (siehe engine2/README.md). Diese alte Engine nur noch fuer alte Stories.**

# Video-Generator

`python engine/gen.py stories/<name>.json` erzeugt `out/<name>.mp4` (1080x1920, 60-150 s, Ziel ca. 90-120 s = ca. 20-26 beats). Dauer: ca. 15-25 Minuten auf 2 Kernen.
Muster: `stories/marrow_stranger.json`. Vorschau aller Szenen: `python engine/gen.py __preview__ out/<name>_work`.

Aufbau: `beats` = je ein Satz Sprechertext (`line`), `energy` 0-3 (Musikdichte), `shots` mit `type`, `w` (Gewicht der Dauer), optional `banner` (Liste mit 1-2 Zeilen), `banner_col`.
Figuren: man, man2, woman, woman2, priest, priest2, doctor, doctor2. Zeilen (`row`) fuer people `[name, x, row]`: 0 hinten, 1 mitte, 2 vorne; x 100-950.
Stimmung (`mood`): stand, tired, ears, gasp, dance, march, preach, axe. `head`: calm | alt (Gesichtsausdruck). `grade`: day, dawn, dusk, night.

Szenentypen:
- street: Strasse mit people, pan [x0,x1] (0-2400), moon, daycard "DAY 3", zoom [a,b]
- crowd: wie street, aber statisch mit Menschenmenge, `bgx`
- walk: laufende Gruppe
- face: Grossaufnahme `char`, `mood`, `head`, `fx` sweat|tear, `bg` street|belfry
- council: Ratssaal mit `elders` [[name,x,hoehe,head,phase],...]
- march: lila Silhouetten (weapon axe|none)
- flood: Strasse, steigendes Wasser `water` [von,bis] (y-Pixel, 1900 unten)
- belfry: Glockenturm, Glocke schwingt (`man` mit Axt optional)
- bell_close: Glocke gross
- choice: Schlusskarten `a`, `b` [Titel, Untertitel], `question`
Hinweis: Hintergruende sind ein mittelalterliches Dorf. Geschichten muessen dazu passen. Keine neuen Bilder erzeugen (kostet Geld).
