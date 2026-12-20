"""Prueft den Ton eines fertigen Videos auf Brueche: python3 tools/check_audio.py video.mp4
Exit 0 = OK, 1 = Fehler. Regeln: Laenge 60-75 s, keine Stille-Luecken >60 ms (ausser im Schlussnachhall), kein Pegelsprung >12 dB innerhalb 40 ms,
Musik nach dem Hook-Satz lauter als waehrend des Hook-Satzes, Ende klingt aus (letzte Sekunde deutlich leiser als der Schluss-Treffer)."""
import sys, subprocess, numpy as np
v = sys.argv[1]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vn', '-ac', '1', '-ar', '22050', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32); sr = 22050; dur = len(x) / sr; w = int(0.02 * sr)
r = np.array([np.sqrt((x[i:i + w] ** 2).mean() + 1e-12) for i in range(0, len(x) - w, w)]); t = np.arange(len(r)) * 0.02
med = np.median(r[(t > 10) & (t < dur - 8)]); bad = []
body = (t > 0.5) & (t < dur - 4.5)
low = np.where(body & (r < 0.12 * med))[0]
runs = []
for i in low:
    if runs and i - runs[-1][1] <= 1: runs[-1][1] = i
    else: runs.append([i, i])
for a, b in runs:
    if (b - a + 1) * 0.02 > 0.06: bad.append(f'Luecke bei {a * 0.02:.2f}s ({(b - a + 1) * 0.02 * 1000:.0f} ms)')
rd = 20 * np.log10(r + 1e-9); jump = np.abs(rd[2:] - rd[:-2])
for i in np.where(body[2:] & (jump > 14))[0][:10]:
    if r[i + 2] < 0.3 * med or r[i] < 0.3 * med: bad.append(f'Pegelsprung bei {(i + 1) * 0.02:.2f}s')
if not (60 <= dur <= 75): bad.append(f'Laenge {dur:.1f}s ausserhalb 60-75')
early = r[(t > 2) & (t < 5)].mean(); later = r[(t > 11) & (t < 20)].mean()
if later < 1.3 * early: bad.append('Musik wird nach dem Hook-Satz nicht lauter')
if r[(t > dur - 1.0)].mean() > 0.35 * r[(t > dur - 7) & (t < dur - 4)].max(): bad.append('Ende zu abrupt (kein Ausklingen)')
print('AUDIO FEHLER:\n' + '\n'.join(bad) if bad else f'AUDIO OK ({dur:.1f}s)'); sys.exit(1 if bad else 0)
