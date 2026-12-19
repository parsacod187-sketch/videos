"""Nimmt fertige Shorts auf, legt sie auf den Branch 'media' (ohne Historie) und traegt sie in die Warteschlange ein.
Aufruf: python tools/publish_day.py stories/a.json out/a.mp4 [stories/b.json out/b.mp4 ...]
Danach gibt es pro Video eine oeffentliche URL fuer Instagram (Ausgabe als JSON)."""
import json, os, shutil, subprocess, sys, datetime
REPO = "parsacod187-sketch/videos"
def sh(*a, **k): return subprocess.run(a, check=True, text=True, capture_output=True, **k)
pairs = list(zip(sys.argv[1::2], sys.argv[2::2])); assert pairs, "keine Videos"
today = datetime.date.today().isoformat()
sh("python3", "system/qc.py", pairs[0][1], "shorts") if False else None
tmp = "/tmp/media_branch"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
queue = json.load(open("queue.json")); topics = json.load(open("system/topics.json")); out = []
for story_path, mp4 in pairs:
    st = json.load(open(story_path)); slug = os.path.splitext(os.path.basename(story_path))[0]
    r = subprocess.run(["python3", "system/qc.py", mp4, "shorts"], capture_output=True, text=True)
    if r.returncode != 0: print("QC abgelehnt:", slug, r.stdout.strip()); continue
    name = f"{today}_{slug}.mp4"; shutil.copy(mp4, os.path.join(tmp, name))
    if any(i["file"] == f"media/{name}" for i in queue): continue
    queue.append({"file": f"media/{name}", "kind": "shorts", "title": st["title"], "description": st["description"], "tags": st.get("tags", []),
                  "privacy": "public", "uploaded": False, "ig_caption": st.get("ig_caption", "")})
    topics.append({"date": today, "topic": st.get("topic", st["title"]), "format": "short", "tags": st.get("tags", [])})
    out.append({"slug": slug, "url": f"https://raw.githubusercontent.com/{REPO}/media/{name}", "ig_caption": st.get("ig_caption", ""), "title": st["title"]})
if not out: sys.exit("nichts zu veroeffentlichen")
tok = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True).stdout.strip()
sh("git", "init", "-q", cwd=tmp); sh("git", "checkout", "-q", "-b", "media", cwd=tmp)
sh("git", "-c", "user.name=bot", "-c", "user.email=bot@users.noreply.github.com", "add", "-A", cwd=tmp)
sh("git", "-c", "user.name=bot", "-c", "user.email=bot@users.noreply.github.com", "commit", "-qm", f"media {today}", cwd=tmp)
sh("git", "remote", "add", "origin", tok, cwd=tmp); sh("git", "push", "-q", "-f", "origin", "media", cwd=tmp)
json.dump(queue, open("queue.json", "w"), indent=2, ensure_ascii=False); json.dump(topics, open("system/topics.json", "w"), indent=2, ensure_ascii=False)
sh("git", "add", "queue.json", "system/topics.json"); sh("git", "commit", "-qm", f"queue {today}"); sh("git", "pull", "-q", "--rebase", "origin", "main"); sh("git", "push", "-q", "origin", "HEAD")
print(json.dumps(out, indent=2))
