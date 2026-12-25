# Handoff: History & More (Stand 2026-12-25)

## Aktueller Stand (gilt vor allem, was weiter unten steht)
- Gerendert wird nur noch mit `engine2` (Doku: `engine2/README.md`, Vorlage: `stories/vorlage_v3.json`, 15 Beats, ca. 63 s). `engine/` liefert nur noch die Sprachmodelle.
- Ablauf: Stories schreiben -> `tools/check_story.py` -> Hook-Stimme -> Vorschau -> Rendern -> `system/qc.py` + `tools/check_audio.py` -> `tools/publish_day.py` -> Instagram -> E-Mails -> `tools/log_event.py`.
- `tools/publish_day.py` prueft QC und Ton selbst, traegt `queue.json` UND `system/topics.json` ein (Themen NICHT zusaetzlich von Hand anhaengen), committet Stories + Hook-Stimmen und pusht auf main, auch bei losgeloestem HEAD. `--dry-run` zeigt nur, was passieren wuerde.
- Videos bleiben 4 Tage auf dem Branch `media`. Vorher wurde er taeglich ueberschrieben, dadurch waren die Download-Links aelterer E-Mails tot.
- Protokoll: `python3 tools/log_event.py ok "Instagram: ..." "E-Mails: ..."` statt status.json von Hand zu aendern (sonst Merge-Konflikt mit dem Upload-Workflow).

---
# Aelterer Stand (2026-12-20, teilweise ueberholt)

## Kanal
- YouTube + Instagram `historyandmore_ai` (Account-ID 17841468538822731). TikTok: manueller Upload durch den Besitzer.
- Alle Videoinhalte auf Englisch, Berichte und Mails an den Besitzer auf Deutsch.
- Repo: `parsacod187-sketch/videos` (Arbeitsordner `/home/claude/videos`). Branch `media` enthält die Videodateien, `main` Code, Stories, `queue.json`, `status.json`.

## Taeglicher Ablauf (geplanter Task)
1. `git pull --rebase origin main`, lesen: `engine/README.md`, `stories/marrow_stranger.json` (Vorlage), `system/config.json`, `system/topics.json`, `status.json`.
2. 3 neue Geschichten schreiben: `stories/<datum>_<a|b|c>.json`. Themen aus `topics.json` nicht wiederholen.
3. Rendern, nacheinander (je ca. 9 Min): `OUT=/home/claude/out python3 engine/gen.py stories/<slug>.json`. Danach `python3 engine/gen.py __preview__ <out>/<slug>_work` und `preview.png` ansehen.
4. QC: `python3 system/qc.py <mp4> shorts` muss "QC OK" ausgeben.
5. Veröffentlichen: `python3 tools/publish_day.py stories/a.json out/a.mp4 ...`. Das Skript schiebt auf `media`, ergänzt `queue.json` und `topics.json`. Ein GitHub-Workflow lädt dann zu YouTube hoch.
6. Instagram: `instagram_create_video_post` (is_ai_generated=true, share_to_feed=false), je Video einmal.
7. Gmail: je Video eine Mail an claudemachmichreich@gmail.com ("TikTok n/3: Titel", Download-URL + englische Beschreibung).
8. Protokoll in `status.json` unter `events`, pushen. Später `queue.json` prüfen (`uploaded`, `failed`).

## Stolpersteine (am 2026-12-20 aufgetreten)
- Frische Umgebung: Pakete fehlen. Installieren mit `pip install --break-system-packages soundfile kokoro-onnx cairocffi`.
- Vor dem Rendern setzen: `export KOKORO=$PWD/engine/models/kokoro.onnx VOICES=$PWD/engine/models/voices.bin`.
- `walk`-Szenen brauchen `people`, sonst bleibt die Szene leer.
- `publish_day.py` endet mit `git push origin HEAD`. Bei losgelöstem HEAD scheitert das. Dann von Hand: `git add stories/<datum>_*.json && git commit && git pull --rebase origin main && git push origin HEAD:refs/heads/main`. (`media` und `queue.json` waren da schon gepusht bzw. committet.)
- Öffentliche Video-URL: `https://raw.githubusercontent.com/parsacod187-sketch/videos/media/<datum>_<slug>.mp4` (Datum steht doppelt im Namen).
- Keine Figma-Bildgenerierung, keine Weave-Modelle, nichts Kostenpflichtiges (`max_paid_image_credits_per_day: 0`).

## Stand heute (2026-12-20)
| Video | YouTube-ID | Instagram Media-ID |
|---|---|---|
| The Candle That Drank Years (1391), SNUFF or BURN | xsWtPkutg9I | 18114753886900254 |
| The Silent Week of Hollowmere (1366), SILENT or SPEAK | p0l1i7s3stM | 18245195341317379 |
| The Sealed Letter of Thornwick (1388), OPEN or BURN | nQxSK6POLu0 | 18106087217543581 |

- QC bei allen OK, YouTube `uploaded=true`, 3 TikTok-Mails gesendet, `status.json` ergänzt.
- Bereits früher veröffentlicht (2026-12-19): Bell of Ashvale, Stranger of Marrow, Bridge Toll, Last Loaf, Wishing Well.

## Offen / Hinweise
- TikTok: Upload der 3 Videos macht der Besitzer; "KI-generierter Inhalt" einschalten.
- TikTok-Profil: Avatar `/home/claude/profile/avatar_1080.png` (Kerze, "HISTORY & MORE") und Bio wurden vorgeschlagen, nicht eingerichtet. Bio: `Dark medieval tales 🕯️ You decide the ending. New story daily. AI-made fiction`
- Mögliche Verbesserung: Szenentyp `bell_close`/`belfry` zeigt eine Glocke, passt nicht zu Kerzen-Geschichten. Für Kerzen o. ä. besser Gesichter/Council nutzen.
- Trendrecherche per WebSearch lieferte kaum Konkretes, Themenwahl lief über eigene Muster (Moral-Dilemma, Wendung, Frage am Ende).


## Update 2026-12-20 (mittags): Laenge + neuer Stil
- Shorts muessen 60-150 s lang sein (Ziel 90-120 s). QC (`system/config.json`) und Task-Prompt wurden angepasst; die ersten 8 Videos (19.+20.12.) waren nur ca. 50 s lang und sind unveraendert online.
- Neuer Bildstil (Engine2) wird ab sofort fuer alle neuen Videos benutzt: `python3 engine2/gen2.py stories/<slug>.json`, Doku in `engine2/README.md`, Vorlage `stories/vorlage_v2.json`.
- Musik ist selbst synthetisiert (aehnlich den Referenz-TikToks, aber keine fremde Tonspur).
- Musik (13:20): Beide Referenz-Tracks wurden mit UVR-MDX-NET-Inst_HQ_3 (audio-separator) in Musik/Stimme getrennt; die Musikbetten liegen als `engine2/music/ref_a.m4a` und `ref_b.m4a`. Story-Feld `music`: `ref_b` (Standard) oder `ref_a`. Puls ca. 0,44 s (B) bzw. 0,42 s (A), Loop beat-genau.
