# "In this town..."-Videos (Kloetzchen-3D, seit 2026-12-25)
# REGELN ab 2027-01-03 (gehen ALLEN Abschnitten darunter vor, Auftrag des Besitzers vom 2027-01-02)
## Tagesprogramm
6 Videos: genau 1 Short "In this town" (`series='town'`, Pflichtanfang "In this town, ..."), 4 Faceless-Shorts und 1 langes Faceless-Video (16:9, 8-12 Min, `format='long'`), alle `engine='flat'`. Faceless = `series='faceless'`, KEIN "In this town" im Titel oder Text. Slugs: `<datum>_town_a`, `<datum>_fl_b|c|d|e`, `<datum>_fl_long`.
## 2D-Comic-Engine (`engine='flat'`, town/flat.js)
- Der Besitzer will diesen Stil statt der 3D-Kloetzchen. Muster: town/tag_flat_muster.py, Figuren: town/flat_figuren.py (`from flat_figuren import *`, `cast=CAST2`). Hauptfigur `you` = Zuschauer (weisser Kopf, tuerkiser Haarbueschel, oranger Hoodie), muskuloes `buffyou`, dazu kid friend prof boss seller grandma mom baker teacher, Tiere dog cat cow goose owl hare pigeon chicken. Eigene Figuren: skin white|light|tan|brown|dark|green|grey|blue, build normal|buff|fat|kid|thin, hair tuft|short|spiky|long|bun|pigtails|curly|sides|bald, hat, glasses, beard, stache, tie, coat, cape, hood, apron, stripes, dress, sleeveless.
- Gleiche Kurzschreibweise wie bisher (L S A O cam). `names` fuer Orte/Dinge: `node town/render.js <work> names`. Nicht die Figur anderer Kanaele nachbauen (kein lila Kringel-Haar usw.), keine bekannten Figuren.
- anim zusaetzlich: lift think flex punch fly fall kneel. Gesichter zusaetzlich: think dead tired sick proud. Dinge mit Text: sign arrow tv laptop phone calendar weight paper box trophy bubble thought label question. fx zusaetzlich: speed focus lightning bubbles zzz. Orte zusaetzlich: gym office lab hospital beach desert city space moonland ocean ice stage forest cave rays plain grid (`setopt=dict(color=)`).
- Licht, Kantenlicht, Schatten, bewegte Umgebung (Wolken, Autos, Staub, Wellen), Gefuehlszeichen am Kopf, weiche Posenwechsel und Vordergrund kommen automatisch. Orte mit den meisten Details: street city park room kitchen class gym lab office beach space forest lake farm stage ocean. rays/plain/grid nur kurz einsetzen (wenig Details).
- Rendern: Short ca. 1 Min, langes Video ca. 10-15 Min. Kopie nach /tmp/b ist nicht noetig.
## Stimme (town/voice.py, kostenlos, Stimmung je Zeile)
Automatisch aktiv. Stimmung kommt aus dem Gesicht der ersten Figur, oder `mood=` in der Zeile: wow joy tell sly fear sad warm angry. Jede Aufnahme wird per Spracherkennung geprueft und wiederholt. Faceless: `narrator=dict(voice='am_michael',pitch=1.0)`, Town: af_heart. Bezahlte Stimmen sind ausgeschlossen (Besitzer hat kein Geld dafuer).
## Lange Videos: Bauplan fuer Bindung (Muster: town/tag_2027-01-04_long.py, 163 Zeilen, 9 Min)
1. Auftakt 25-35 s = ein Moment kurz vor dem Ende, mit einem sichtbaren Raetsel ("her sketchbook just fell open"), dann Rueckblende. 2. Zwei Hinweise frueh sichtbar einbauen, die am Ende alles erklaeren. 3. Zaehler im Bild: je Einstellung `hud=dict(l='DAY 7', rt='REMEMBER YOU:', r=0, rc=Farbe)`, der sich erst am Hoehepunkt dreht. 4. Kapitel alle 40-60 s ("Year one."), jedes mit eigenem Gag UND neuer Information. 5. Wechsel: lustig, ruehrend, Tiefpunkt bei 50-60 %, Entdeckung bei 75 %, Aufloesung, Gag nach der Aufloesung, Rueckgriff auf einen fruehen Witz. 6. Mindestens 5 sprechende Figuren mit eigener Stimme. 7. Letzte Zeile: eine persoenliche Frage, die man gern beantwortet. 8. Ziel 9-12 Min (ab 8 Min sind Werbepausen in der Mitte moeglich). Jedes Mal eine ANDERE Grundidee, ein anderer Zaehler und eine andere Kapitellogik.
- Ablauf: Stimmen beim ersten Mal ca. 15 Min, Rendern ca. 20-25 Min. Denselben make.py-Befehl wiederholen, bis "fertig" kommt (arbeitet weiter). Dateien ueber 90 MB packt make.py selbst neu.
- Vorschaubild: `thumb=dict(text='WHO ARE YOU?!', shot=S(...))` mit eigens gebauter Einstellung (2 Figuren, starke Gesichter, noblink=1).
- Kurze Pointen (1-3 Woerter) nicht unter einen Effekt legen: sfx erst NACH dem Wort. Neue Dinge: pancake potato bench sketch(what=) portrait(face=) gallery bike wallet. Figur mit `ink=1` hat Tinte an den Haenden.
## Faceless-Formate (jeden Tag mischen, nie zweimal dasselbe Format am Tag)
1. "What If You ...?" in Du-Form, absurde Bedingung + Zahl oder Zeitraum, Eskalation, Wendung, die emotional trifft. 2. "Why ...?" ueberraschende Wissenschaft/Koerper/Tiere. 3. Wahre kuriose Geschichte. 4. Raetsel/Paradox mit Aufloesung am Ende. 5. Selbsttest/Alltagspsychologie ohne Ratschlaege.
Formate 2, 3 und 5: jede Tatsache vorher mit WebSearch + web-fetch an zwei serioesen Quellen pruefen, Quellen in die Beschreibung ("Sources: ..."). Keine Ratschlaege zu Gesundheit, Geld, Recht, Politik.
Beleg (2026-12/2027-01, Schaetzwerte von OutlierKit/vidIQ): Kanal @mikoif, 48 lange "What If You"-Videos, ca. 69 Mio. Aufrufe, Schnitt 26 Min, Titelmuster "What If You [verb] [absurd] for [time]?".
## Schutz vor "inauthentic content" (YouTube sperrt sonst die Einnahmen, geprueft werden Hauptthema, meistgesehene und neueste Videos)
Jedes Video braucht eigene Handlung, eigenen Ausgang, andere Orte, anderen Aufbau und andere Schlusszeile. Nicht jedes Video mit "A or B?" beenden (hoechstens 2 von 6). Keine austauschbaren Schablonen, keine erfundenen Experten, keine leidenden Tiere als Masche.

# NEUE REGELN ab 2027-01-02 (gehen allen aelteren Abschnitten unten vor)
## Tagesprogramm (Nutzerwunsch 2027-01-01)
Nur YouTube, KEIN Instagram mehr. Pro Tag 4 Shorts "In this town", 1 Meme-Short (`format='meme'`), 1 langes Video 16:9 (`format='long'`, ab 5 Min). Feld `publish_at` (UTC) fuer den FOLGETAG: Shorts 9, 11, 13, 15, 17 Uhr Berlin, langes Video 20 Uhr Berlin (= 14 Uhr New York, 19 Uhr London).
Keine Mindestlaenge von 60 s mehr: Shorts 20-75 s, Ziel 30-45 s, 13-16 Zeilen. Meme 18-58 s, Ziel 20-30 s.
## Opener (wichtigste Stellschraube: 36-59 % wischen sofort weg, danach faellt die Kurve bis Sekunde 10-15 am staerksten)
- Zeile 0 = Regel UND verrueckter Moment in einem Satz, beginnt mit "In this town, ...": "In this town, the goose is the police! And she just arrested my grandma!"
- Erstes Bild zeigt den Moment schon in Bewegung (Gesichter gross, `sfx=['boom']`, `shake`, `big=dict(text='ARRESTED!')`), nie eine ruhige Totale.
- Keine Beispielreihe danach, sofort der Konflikt. Jede Zeile bringt etwas Neues. Hinweis auf die Wendung frueh sichtbar einbauen.
- Schluss: A-oder-B-Frage ("A, ...? Or B, ...?") mit `big='A or B?'`, letzte Zeile so, dass der Neustart passt.
- Tiere als Hauptfigur in mindestens 4 von 5 Shorts.
## Vorschaubild langes Video (Auftrag des Besitzers 2027-01-02: selbst erledigen)
1. In der langen Story `thumb=dict(line='Anfang einer Zeile mit ausdrucksstarkem Bild', text='MAX 3 WOERTER', dt=1.2)` setzen (Bild mit grossem Gesicht, ohne Bildtext der Engine, z. B. traurige/geschockte Figur + Tier).
2. Nach dem Rendern: `python3 tools/make_thumb.py town/stories/<slug>.json <mp4> <out>/<slug>_town` -> `town/thumbs/<slug>.jpg` (1280x720, gelber Text, Zoom schneidet Untertitel ab). Ansehen; committen und pushen, damit die Datei unter https://raw.githubusercontent.com/parsacod187-sketch/videos/main/town/thumbs/<slug>.jpg erreichbar ist.
3. Setzen geht erst, wenn das Video hochgeladen ist (queue.json hat dann `video_id`; der Workflow-Token darf keine Thumbnails setzen). Zu Beginn jedes Laufs: fuer jeden langen Queue-Eintrag mit `video_id` ohne `thumb_set` mcp__Windsor_ai_for_Social_Media__youtube_update_video_thumbnail (account 226145, image_url wie oben) aufrufen, bei Erfolg `thumb_set: true` in queue.json eintragen. Fehlermeldung "not verified" = Kanal nicht per Telefon verifiziert (https://www.youtube.com/verify): einmal per Push an den Besitzer melden, nicht bei jedem Lauf.
## Engine (neu, rechnet selbst)
- Regie `stage()`: Figuren und Dinge werden auseinandergeschoben, `walk/run/creep` laeuft immer wirklich, Blickrichtung = Laufrichtung, wer `x` oder `z` als [von,bis] hat, geht statt zu rutschen. Haeuser/Laeden rutschen automatisch an die Strassenzeile und ersetzen Stadthaeuser.
- Kamera `fitCam()`: Koepfe samt Hut immer im Bild, nicht unter Untertitel oder Bildtext. `nofit=1` schaltet es fuer reine Gegenstands-Bilder ab.
- PRUEFUNG `audit`: make.py meldet "BILDFEHLER Zeile n: ..." (steckt in, Gesicht verdeckt, Kopf abgeschnitten, Untertitel verdeckt, leeres Bild) und rendert nicht, bevor "BILD OK" steht. Trotzdem Kontaktbogen `preview1.jpg` (lang: 1-4) ansehen: Was gesagt wird, muss zu sehen sein.
- anim auch als Liste: `['walk','point']` (Wechsel am Ziel, weich ueberblendet; `at=` Sekunde). Neu: phone, shrug, cry; Tiere: sit, lie, eat, groom, dance, jump, angry. Wer spricht, gestikuliert und bewegt den Mund nach dem Ton.
- Tiere `kind`: dog cat hare cow (color, color2, scarf, glasses, hat), pigeon goose chicken owl (color, scarf, glasses, hat).
- Neue Dinge: backpack cabbage paper(text=,ink=) key watch lantern suitcase scarf specs tophat mirror frame(who=|text=) pizza pool mic bowl(fill=) vase fence bus coop nest eye2(Wesen mit gelben Augen). Neue Orte: road yard lake farm cellar parlor. `street` = Platz vor der Strasse, `road` = auf der Strasse.
- `noblink=1`, `look=[0,0]` (kein automatischer Blickkontakt), `look_=dict(hat=None)` (Aussehen nur in dieser Einstellung), `nocol=1` (keine Kollision), `bg=1` (zaehlt nicht fuer die Kamera).
- Stimme: af_heart (Satz fuer Satz, Ausrufe schneller und hoeher). Kurze Saetze mit ! und ? klingen am lebendigsten. TTS wird in /tmp/tts_cache gespeichert.
- Musik: eigene Beats mit Bass und Hook-Melodie (silly, chase, spooky, sweet). Keine fremden Songs einbauen.
- Waehrend eines Renders town/ nicht aendern: vorher nach /tmp/b kopieren (engine/models verlinken) und dort rendern.
- make.py rendert in Stuecken und macht nach einem Abbruch weiter. Hintergrundprozesse koennen beendet werden, deshalb im Vordergrund: `bash town/render_resume.sh town/stories/<slug>.json` (hoechstens 9 Min je Aufruf, Timeout 600000) wiederholen, bis "fertig" erscheint. OUT immer gleich lassen.
- Vorschaubild fuer das lange Video: town/thumbs/<datum>_long.jpg (1280x720, grosses Gesicht, hoechstens 3 Woerter), nach dem Upload mit mcp__Windsor_ai_for_Social_Media__youtube_update_video_thumbnail setzen (account 226145).
- Langes Video: `{CHAPTERS}` in der Beschreibung wird durch Kapitelmarken ersetzt (Zeilen "Night one." usw.). Datei fuer GitHub unter 95 MB halten, sonst mit `-crf 23` neu packen.
Muster: `town/tag_2027-01-02.py` (Shorts, Meme), `town/tag_2027-01-02_long.py` (lang).
## YouTube-Limit
6 Uploads pro Tag (API). Reihenfolge beim Veroeffentlichen = Warteschlange: a, b, long, c, d, m. Was nicht mehr passt, laedt der Workflow am naechsten Morgen um 7:17 UTC hoch, rechtzeitig fuer 13 Uhr.

Eigene Figuren und eigene Stadt, komplett selbst gerendert (three.js), Erzaehler lokal (Kokoro), Musik und Effekte selbst synthetisiert. Kostet nichts.
Alles im Video ist ENGLISCH. NIE "Roblox", andere Spielemarken, deren Logos oder Original-Figuren verwenden (Titel, Tags, Schilder, Text): Roblox erlaubt Logo und klassische Avatare in kommerziellen Inhalten nicht. make.py bricht dann ab.

## Ablauf
1. `town/topics.json` lesen, nichts wiederholen (auch keine aehnliche Regel und keinen aehnlichen Twist).
2. Stories mit der Kurzschreibweise schreiben: eigenes Python-Skript, `sys.path.insert(0,'town'); from dsl import *`, Muster `town/beispiel.py` komplett lesen. Ergebnis: `town/stories/<datum>_town_a|b|c.json`.
3. `OUT=/home/claude/out python3 town/make.py town/stories/<slug>.json --preview` -> prueft Story, baut Ton, erzeugt ein Bild je Einstellung in `out/<slug>_town/pv/`. JEDES Bild ansehen (Kontaktbogen `preview.jpg`), Fehler beheben.
4. Rendern ohne `--preview` (ca. 7 Minuten je Video, nacheinander, im Hintergrund mit nohup).
5. `python3 town/check.py town/stories/<slug>.json out/<slug>.mp4` muss `TOWN OK` melden. HINWEISE ansehen: Zahlen ("9,000" statt "nine thousand") sind harmlos, sonst Schreibweise ueber `spoken=` anpassen.
Pakete: `pip install --break-system-packages soundfile kokoro-onnx sherpa-onnx`. Modelle werden beim ersten Lauf geladen. Playwright/Chromium ist vorinstalliert.

## Story-Regeln (das Wichtigste)
- 24-28 Zeilen, 60-80 s, Ich-Erzaehler (Kind), kurze gesprochene Saetze, hoechstens 16 Woerter je Zeile.
- Zeile 0 = verruecktester Moment der Geschichte ("My whole town is floating away, and it's because I was polite."). Zeile 1 oder 2 = die Regel: "In this town, ...". Genau EINE Regel, absurd, sofort sichtbar, haengt an etwas Alltaeglichem und hat einen Preis.
- Aufbau: Regel -> 3-4 schnelle, komische Beispiele -> warum der Erzaehler ein Problem damit hat -> "But then..." -> Lage eskaliert in sichtbaren Schritten -> TWIST -> Loesung, die die Regel clever benutzt -> letzte Zeile = Cliffhanger, der den Anfang umdreht oder ein neues Problem oeffnet. Keine Moral am Ende.
- Der Twist deutet etwas um, das vorher schon zu sehen war (der unhoefliche Buergermeister haelt alle Seile; die Zahl ist ein Lieferdatum, der verschwundene Laeufer steht im Karton). Alles, was die Loesung braucht, vorher einbauen.
- Danach Logik gegenlesen: Wer weiss was, wer ist wo, widerspricht sich etwas?
- Pro Tag mischen: mindestens eine lustige (`mood` silly) und eine spannende (`mood` spooky). Dritte frei. Jugendfrei, kein Blut, keine Waffen, keine echten Personen.
- Jede Zeile zeigt genau das, was gesagt wird. Bei Zeilen ueber 3 s zwei Einstellungen. Nie zweimal dieselbe Einstellung hintereinander.
- Pointen Luft geben: `pre`/`post` (Sekunden Pause), `silence=[Zeilen]` schaltet die Musik weg, `music_changes=[[Zeile, mood]]`, `twist=Zeilenindex`.

## Bausteine
`L(text, S(...), S(...), who=, spoken=, pre=, post=, speed=)`; `S(set, cam, [A(...)], [O(...)], time=, fx=, fxat=[x,y,z], fxt=, sfx=['pop',['thud',.6]], shake=, shakedecay=1, flash=1, vignette=.5, tint=, ropes=[[figur, figur oder [x,y,z]]], big=dict(text=,color=), setopt=, w=Anteil)`
`A(figur, x, z, anim, face, ry=Grad)`: x etwa -2..2 (Hochformat ist schmal), ry 0 = schaut zur Kamera, 90 = nach rechts, -90 = nach links. `[von, bis]` animiert x, y, z, ry, rz, scale; `t0`, `dur`, `ease` pop|in|lin; `face=['shock','happy']` wechselt; `tag='123'` oder Liste = Text ueber dem Kopf; `hold='gift'` oder `dict(o=,scale=,y=,z=)`: Hoehe y so waehlen, dass das Gesicht frei bleibt (Torte .95, Geldsack .62).
- anim: idle walk run jump cheer wave scared float point pointup hold strain sit eat laugh dance ballet lie fall sneeze hug creep handsup freeze
- face: happy laugh shock scared sad cry angry smug neutral sleepy evil love frozen
- set: street bank townhall school park room kitchen class jail sky shelf void; time: day sunset night inside spooky storm
- cam: wide full mid close face low high top sky far, mit `cam(name, figurindex, 'push|pull|left|right|orbit|zoom|rise|spin|none', x=, y=, d=, rise=)`. Ohne Figurindex passt die Kamera automatisch alle ins Bild (`bg=1` bei Hintergrund-Dingen).
- Dinge: tree house shop sign float_text car lamp mailbox bench table chair cake food moneybag flower pepper bars gift megaphone bed clock door boxpack coin rock crate phone balloon slippers ufo statue
- fx: confetti rain money dust hearts sneeze snow sparkle smoke; sfx: siehe `SFX` in audio.py; mood: silly spooky chase sweet
- Stammfiguren in `cast.json` (baker teacher runner girl bully grandma mom), eigene Figuren in `cast` der Story: skin light|tan|brown|dark, shirt, pants, shoes, hair short|spiky|long|bun|pigtails|sides|bald, hairColor, hat top|cop|beanie|chef|helmet|cap|crown|party, beard, stache, glasses, mask, tie, badge, apron, stripes, logo, dress, belly, lash, kind dog|pigeon, voice=dict(voice=,pitch=,speed=).
- Der Erzaehler `me` bekommt in jeder Story ein anderes Aussehen. Stimmen: am_puck (Kind), am_onyx/am_fenrir (tief), am_michael, af_heart, af_bella, af_sky.
- Fehlt ein Ding oder Ort: in `town.js` bei OBJ/SETS ergaenzen (nur hinzufuegen), nicht um die Luecke herumschreiben.

## Bildfehler vermeiden (Lehren vom 2026-12-26)
- Nie Steine/Haufen mit `z` >= Figur platzieren: Haufen HINTER oder neben die Figur (z0 negativ, x breit), sonst verdecken sie Gesicht oder die ganze Figur. Figur nie mit `lie` unter Gegenstaenden verstecken.
- Gehaltene Dinge klein halten (`scale` <= .8, `y` ~ .95, `z` 1.1), sonst verdecken sie das Gesicht.
- Umarmungen: x der beiden Figuren mindestens 1.7 auseinander. Gruppen: mindestens 1.3 Abstand in x oder unterschiedliches z, sonst durchdringen sich Koerper.
- Im Bett `sit`, `y=.75`, Figur z -.2, Bett z .4 (wie in beispiel.py), nicht `lie`.
- Vorschau-Kontaktbogen jeder Story ansehen und auch ein Video-Raster (`ffmpeg -vf fps=1/1.5,tile`) nach dem Rendern.
## Hashtags (Instagram/TikTok-Caption und YouTube-Tags)
Immer: #inthistown #story #storytime #plottwist #animation #3danimation #cartoon #fyp #shorts + ein Genre (#funny oder #scarystory). YouTube-Tags zusaetzlich 'inthistown','blocky animation','cartoon','fyp'. NIE #roblox oder andere Spielemarken (Markenregel, make.py bricht ab).
## PFLICHT: Jedes Video beginnt mit "In this town, ..." (Nutzerwunsch 2026-12-26, nicht verhandelbar)
Zeile 0 beginnt woertlich mit "In this town," und nennt die Regel. Der verrueckte Moment ("Hook") kommt als Zeile 1. (Aelterer Hinweis "Zeile 0 = verrueckter Moment" gilt nicht mehr.) make.py meldet einen Fehler, wenn Zeile 0 nicht so beginnt.

## Lehren aus Instagram-Zahlen (2026-12-29, Windsor, 12 Reels)
- Skip-Rate 25-30 % ist gut, aber mittlere Sehzeit nur ca. 25-35 s bei 90 s Laenge: Die meisten sehen nur das erste Drittel. Likes kommen erst nach der Pointe, die kaum jemand erreicht. -> Twist frueher (Zeile 12-14 statt 16-17), Ziel 60-70 s statt 90 s, Zeilen <= 12 Woerter.
- Interaktionen nur 1-3 % der Views; nur Silly-Video mit Tier (Pigeon-Mayor, 1719 Views, 42 Interaktionen) ragt heraus. -> Mehr Tier-/Silly-Geschichten, Tiere in Zeile 0/1 sichtbar.
- Die Frage "Would YOU..." steht nur in der Caption. -> Letzte gesprochene Zeile endet mit A-oder-B-Frage ("Pizza or cheese? Comment!") und Frage als Bildtext (big=dict(text=...)).
- Gesprochene Zeile 1 (Hook) muss in 2 s Spannung zeigen; Zeile 0 (Regel) kuerzer, max. 10 Woerter.
- Kein Like-Aufruf im Video: letzte 2 s Text "Like if you'd peek!" einblenden.
- Instagram-Posts mit share_to_feed=false erreichen weniger; erwaegen, auf true zu stellen (Owner-Entscheidung).
- YouTube-Zahlen: Windsor-Quota war erschoepft, spaeter pruefen (Likes/Views je Video, Abschlussrate).

## PFLICHT bei jedem Video: Animation und Ton pruefen und beheben (Nutzerwunsch 2026-12-29)
Gilt zusaetzlich zu qc.py/check.py; Fehler werden in der Story korrigiert und das Video einmal neu gerendert, bevor es hochgeladen wird.
1. Raster dichter ansehen: `ffmpeg -i video.mp4 -vf "fps=1/1.5,scale=216:-1,tile=9x6" -frames:v 1 raster.png`; verdaechtige Kacheln einzeln in Originalgroesse ansehen (`ffmpeg -ss <sek> -i video.mp4 -frames:v 1 f.png`).
2. Typische Fehler: Figuren ineinander oder in Gegenstaenden; Figur schwebt oder steckt im Boden; Gesicht verdeckt (Haufen, gehaltener Gegenstand, Hut/UFO, zu nahe Kamera); Figur falsch herum (ry); falscher Gesichtsausdruck zur Zeile; Gegenstand fehlt, der gesagt wird; leeres oder fast leeres Bild (Zeile ohne sichtbare Figur/Objekt); zweimal dieselbe Einstellung; Text-Untertitel verdeckt Gesicht; Kamera schneidet Kopf ab; Effekte (Rauch/Konfetti) verdecken Bild ueber mehrere Sekunden.
3. Bekannte Schwaechen beheben: Letzte Einstellung nicht leer lassen (Figur ins Bild); Gegenstaende mit `scale`/`y` so setzen, dass sie weder schweben noch Gesichter verdecken; bei Hut-/UFO-Dingen Abstand zum Kopf pruefen.
4. Ton: Hintergrundmusik und Effekte sind in make.py eingebaut (Musik ca. 0,16 mit Ducking unter der Stimme, Effekte 0,20) und muessen nur Hintergrund bleiben: Jede Story braucht `mood`, `music_changes` an Wendepunkten und mehrere `sfx` (pop, ding, whoosh, thud, riser, cheer) an den Pointen; `silence` nur vor Pointen. Check.py-Meldung "schlecht verstaendlich" = Stimme zu leise gegen Musik/Effekte: sfx an der Stelle entfernen oder `speed`/`spoken` anpassen. Musik nie lauter machen als Stimme; Gesamt ca. -15 LUFS bleibt.
5. Pro Video im Bericht eine Zeile: welche Fehler gefunden und behoben wurden.
