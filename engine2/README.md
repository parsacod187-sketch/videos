# Engine2 (neuer Stil, ab 2026-12-20)

Beleuchtetes 2,5D im Look der Referenz-Shorts: Kerzen-/Mondlicht mit Licht-Map, Parallax-Kamerafahrten, Staub, Bokeh, Bloom, Filmkorn,
grosse Wort-fuer-Wort-Untertitel mit farbigen Schluesselwoertern, Titel- und Info-Pills, Entscheidungskarten am Ende.
Musik: Standard sind die Musikbetten aus den beiden Referenz-TikToks (Stimme per KI-Trennung entfernt, Dateien in `engine2/music/`, Erlaubnis des Creators liegt dem Besitzer vor). Sie werden auf Puls-Raster geloopt und unter der Stimme abgesenkt. Alternativ gibt es einen selbst synthetisierten Dark-Ambient-Sound. Keine Bild-Downloads, keine Kosten.

## Aufruf
```
pip install --break-system-packages soundfile kokoro-onnx cairocffi
OUT=/home/claude/out python3 engine2/gen2.py stories/<slug>.json      # -> out/<slug>.mp4, 1080x1920, 60-150 s
python3 engine2/gen2.py __preview__ stories/<slug>.json                # -> out/<slug>_work/preview.png (ein Bild je Shot)
```
Rendern nutzt 2 Prozesse (je ca. 0,25 s/Bild): 90 s Video = ca. 7-9 Minuten. gen2.py bricht VOR dem Rendern ab, wenn die Sprechzeit ausserhalb 60-150 s liegt
(Fehlertext "LAENGE ..."): dann Beats ergaenzen (ca. 4-5 s je Beat) bzw. kuerzen. Ziel 90-120 s = ca. 20-26 Beats.
Vorlage: `stories/vorlage_v2.json` (23 Beats, alle Szenentypen).

## Story-JSON
Felder wie bisher fuer die Veroeffentlichung: `title` (endet auf `#shorts`), `description`, `tags`, `ig_caption`, `topic`.
Zusatz: `pill` (Titel oben, erste 5 s), `pill_sub`, `seed`, `music` (`ref_b` = Pad-Bett aus Referenz B, ruhig-dunkel, Standard fuer Geschichten; `ref_a` = rhythmisches Sound-Design-Bett aus Referenz A, fuer unheimliche/spannende Geschichten; oder synthetisch: Bm Dm Am Em F#m Gm Cm Fm), `voice` (Kokoro, Standard am_michael), `speed` (0.93).
`beats`: Liste, je Beat ein Satz Sprechertext:
```
{"line": "...", "keys": ["Schluesselwoerter","gelb"], "banner": "40 nights. Never shorter.", "banner_color": "blue|red|amber|green|purple",
 "shots": [ {"type": ..., "w": 1.0}, ... ]}      # mehrere Shots je Beat moeglich (w = Gewicht der Dauer)
```
Der letzte Beat ist ein `choice`-Shot (Frage + zwei Karten); sein `line` ist die Frage, z. B. "Would you snuff it out?". Untertitel gibt es dort nicht.

## Shot-Typen (alle mit `cam`: push | pull | still | left | right | slow, optional `env`, `time`, `light`, `seed`)
- `wide`: Totale. `env`, `light`, `obj` (Gegenstand klein im Bild, z. B. candle/bell/well oder null), `focus` [x,y] (Standard [540,1120]).
- `prop`: grosse Nahaufnahme eines Gegenstands `prop`: candle | bell | loaf | letter | coins | key | well. Optional `tally`: 40 (Kreidestriche, die nach und nach erscheinen, nur sinnvoll bei candle).
- `crowd`: Menschenmenge als Silhouetten um eine Lichtquelle (`light` candle/torch/fire), `density` (0.5-1.5).
- `face`: Grossaufnahme. `char`: priest | monk | elder | woman | old_woman | man | farmer | stranger. `emotion`: calm worry fear sad angry awe smile stern.
  `gaze`: left right center down up oder Liste [von, nach]. `age`: Zahl 0-1 oder [von, nach] (altert waehrend des Shots). `side`: left|right (Lichtseite).
- `choice`: Schlussbild: `question`, `a` und `b` je [Titel, Untertitel].

Umgebungen `env`: chapel (Kapelle mit Fenster), street (Dorfstrasse), forest (Wald), hall (Halle mit Fackeln und Bannern).
Zeit `time`: night | dusk | dawn | day. Licht `light`: candle | torch | fire | moon | dawn | day.

## Regeln / Tipps
- Abwechslung: nicht zweimal derselbe Shot-Typ hintereinander, Gesichter hoechstens jeden 3. Beat. Passende Gegenstaende zur Geschichte waehlen (nicht jede Geschichte hat Kerzen).
- Kerzen/Glocken nur, wenn sie in der Geschichte vorkommen. Gesichter wirken am besten bei Emotion + Blickrichtung.
- Alles Englisch (Sprechertext, Banner, Karten). Keine echten Personen, jugendfrei.
- Ausgabe sollte unter 100 MB bleiben (Bitrate ist auf 3,8 Mbit/s begrenzt; 150 s = ca. 70 MB).

## Musik-Synchronisation (ref_a / ref_b)
Die Musik wird nicht geloopt, sondern passend zur Story arrangiert:
- Sprechzeilen werden auf ein 2-Beat-Raster der Musik gelegt (Tempo der Story = Tempo der Musik), Schnitte liegen genau 1 Beat vor dem Sprechbeginn und Shot-Wechsel innerhalb eines Beats auf dem Beat.
- Story-JSON: `"turn": <Beat-Index>` = Wendepunkt (erster Beat mit der Wendung, z. B. "But ..."), `"climax": <Beat-Index>` = Hoehepunkt/Zuspitzung (meist vorletzter oder drittletzter Beat). Defaults: ca. 42 % bzw. Beats-6. Dort baut die Musik einen Riser auf und setzt mit einem Drop ein; die Schlussfrage (choice) bekommt den Schluss-Treffer.
- Im Bild: Zoom-Kick auf jedem Beat (stark auf Downbeats), Zusammenziehen waehrend des Risers, Zoom-Schlag + Lichtblitz beim Drop.
- Musik liegt ca. 6 dB unter der Stimme (lauter als vorher).

## Story-Dramaturgie (PFLICHT, Besitzer-Vorgabe: keine lineare Aufzaehlung)
Vorlage: `stories/vorlage_v3.json` (24 Beats). Aufbau in 4 Akten, mit `turn` und `climax`:
1. Beats 0-5 Hook + ruhiger Aufbau (Ort, Regel, Geheimnis). Erster Satz ist ein Hook.
2. Beats 6-`turn`-1 Eskalation: ein Problem tritt auf und wird mit jedem Beat schlimmer (Zaehler/Banner wie "1 missing", "3 missing", "9 missing"). Ziel: Spannung steigt.
3. `turn` = PLOT-TWIST, der alles Bisherige umdeutet (die Erklaerung war falsch, der Helfer ist der Preis, der Retter ist die Ursache). Danach Enthuellung in kleinen Schritten.
4. `climax` = Hoehepunkt (groesste Zuspitzung, Frist/Preis/letzte Leerstelle), danach 2-3 Beats Dilemma, dann choice.
Keine Beats, die nur Fakten aufzaehlen: jeder Satz muss neue Information oder mehr Druck bringen.
Musik: Drops liegen automatisch auf turn und climax; Loops spielen nur gleichmaessige Stellen (keine Treffer/Luecken), damit nichts "neu anfaengt".

## Musik-Modus "linear" (Standard seit 2026-12-20, ersetzt Loops)
Loops klangen an den Naehten falsch. Jetzt laeuft das Musikbett EINMAL durch (ref_b ab Quell-Beat 16, ca. 63 s Video), die Story wird auf die Treffer gelegt:
Beat `turn` beginnt exakt beim ersten Treffer (28,3 s), `climax` beim zweiten (46,0 s), die choice-Karte beim Schluss-Treffer (58,4 s), danach Nachhall statt abruptem Ende.
Daher: ca. 15-16 Beats, Saetze kurz (max. ca. 10 Woerter). gen2.py rechnet die Beat-Laengen selbst aus und meldet "ZU VIEL TEXT", wenn ein Abschnitt nicht passt.
Vorgabe: Beat 0 Hook (gesprochen), 1-5 Aufbau (5 Beats), turn = Beat 6, 6-10 Enthuellung (5 Beats), climax = Beat 11, 11-13 Dilemma (3 Beats), Beat 14 = choice. Genau diese Struktur beibehalten (turn=6, climax=11, 15 Beats), siehe stories/vorlage_v3.json. Nur ref_b ist darauf eingestellt (ref_a: LIN-Tabelle in audio2.py, noch ungetestet).


## Neue Umgebungen und Gegenstaende (2026-12-21, Besitzer-Freigabe fuer Abwechslung)
- `env`: zusaetzlich `harbor` (Hafen/Meer mit Schiffen und Kai), `desert` (Duenen, Sonne, Karawane; `time` dusk/dawn/day/night), `castle` (Burgmauer mit Tuermen und Tor).
- `prop`: zusaetzlich `ship` (steht auf Wasser, auch als `obj` bei wide), `hourglass`, `crown`, `anchor`, `compass` (schwebend wie key/letter).
- Nur additiv (art.py ENVS/PROPS, kleine Anpassungen in scenes2.py fuer `ship`); Format, Musik und alte Geschichten unveraendert.
