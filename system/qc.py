"""Qualitaetspruefung vor dem Upload. Exit-Code 0 = ok, 1 = abgelehnt."""
import json, re, subprocess, sys

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def check(path, kind="shorts", cfg_path="system/config.json"):
    cfg = json.load(open(cfg_path))["qc"]; rule = cfg[kind]; errs = []
    p = run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height", "-show_entries",
             "format=duration", "-of", "json", path])
    if p.returncode != 0:
        return ["Datei nicht lesbar"]
    info = json.loads(p.stdout); st = info.get("streams", [])
    v = [s for s in st if s["codec_type"] == "video"]; a = [s for s in st if s["codec_type"] == "audio"]
    dur = float(info["format"].get("duration", 0))
    if not v: errs.append("kein Video")
    else:
        if (v[0]["width"], v[0]["height"]) != (rule["width"], rule["height"]):
            errs.append(f"Aufloesung {v[0]['width']}x{v[0]['height']} statt {rule['width']}x{rule['height']}")
    if not a: errs.append("keine Tonspur")
    if not rule["min_s"] <= dur <= rule["max_s"]: errs.append(f"Dauer {dur:.0f}s ausserhalb {rule['min_s']}-{rule['max_s']}s")
    r = run(["ffmpeg", "-nostats", "-i", path, "-vf", "blackdetect=d=%s:pix_th=0.05" % cfg["max_black_s"], "-an", "-f", "null", "-"])
    for m in re.finditer(r"black_start:([\d.]+).*black_duration:([\d.]+)", r.stderr):
        s, d = float(m.group(1)), float(m.group(2))
        if s > 0.5 and s + d < dur - 1.5: errs.append(f"Schwarzbild bei {s:.1f}s ({d:.1f}s)")
    if a:
        r = run(["ffmpeg", "-nostats", "-i", path, "-af", "volumedetect", "-vn", "-f", "null", "-"])
        m = re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr)
        if not m or float(m.group(1)) < cfg["min_mean_volume_db"]: errs.append("Ton fehlt oder ist zu leise")
    return errs

if __name__ == "__main__":
    errs = check(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "shorts")
    print("QC OK" if not errs else "QC FEHLER: " + "; ".join(errs)); sys.exit(1 if errs else 0)
