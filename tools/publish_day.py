"""Nimmt fertige Shorts auf, legt sie auf den Branch 'media' (ohne Historie) und traegt sie in die Warteschlange ein.
Aufruf: python3 tools/publish_day.py [--dry-run] stories/a.json out/a.mp4 [stories/b.json out/b.mp4 ...]
Danach gibt es pro Video eine oeffentliche URL fuer Instagram (Ausgabe als JSON).
Videos bleiben KEEP_DAYS Tage auf 'media' (Download-Links in den E-Mails), noch nicht hochgeladene immer. Themen traegt dieses Skript selbst in topics.json ein."""
import datetime, json, os, subprocess, sys, tempfile
REPO = "parsacod187-sketch/videos"; KEEP_DAYS = 4
def sh(*a, **k): return subprocess.run(a, check=True, text=True, capture_output=True, **k).stdout.strip()
def dedupe(topics):
    seen, out = set(), []
    for t in topics:
        k = (t["date"], t["topic"])
        if k not in seen: seen.add(k); out.append(t)
    return out
def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]; dry = "--dry-run" in sys.argv
    pairs = list(zip(args[::2], args[1::2])); assert pairs and len(args) % 2 == 0, "Aufruf: story.json video.mp4 [...]"
    if not dry: sh("git", "pull", "-q", "--rebase", "--autostash", "origin", "main")
    today = datetime.date.today(); queue = json.load(open("queue.json")); topics = json.load(open("system/topics.json")); out = []; new = {}; add = ["queue.json", "system/topics.json"]
    for story_path, mp4 in pairs:
        st = json.load(open(story_path)); slug = os.path.splitext(os.path.basename(story_path))[0]; name = f"{today}_{slug}.mp4"
        bad = [r.stdout.strip() for r in (subprocess.run(["python3", *c], capture_output=True, text=True) for c in (["system/qc.py", mp4, {"long": "long", "meme": "meme"}.get(st.get("format"), "shorts")], ["town/check.py", story_path, mp4] if "lines" in st else ["tools/check_audio.py", mp4])) if r.returncode]
        if bad: print("abgelehnt:", slug, "; ".join(bad), file=sys.stderr); continue
        if any(i["title"] == st["title"] or i["file"].endswith(f"_{slug}.mp4") for i in queue): print("schon in der Warteschlange:", slug, file=sys.stderr); continue
        new[name] = os.path.abspath(mp4); add += [story_path] + [os.path.join("engine2", v) for v in st.get("voice_files", {}).values()]
        queue.append({"file": f"media/{name}", "kind": {"long": "long", "meme": "meme"}.get(st.get("format"), "shorts"), "title": st["title"], "description": st["description"], "tags": st.get("tags", []),
                      "privacy": "public", **({"publish_at": st["publish_at"]} if st.get("publish_at") else {}), "uploaded": False, "ig_caption": st.get("ig_caption") or st.get("caption", "")})
        topics.append({"date": today.isoformat(), "topic": st.get("topic", st["title"]), "format": "long" if st.get("format") == "long" else "short", "tags": st.get("tags", [])})
        out.append({"slug": slug, "url": f"https://raw.githubusercontent.com/{REPO}/media/{name}", "ig_caption": st.get("ig_caption") or st.get("caption", ""), "title": st["title"]})
    if not out: sys.exit("nichts zu veroeffentlichen")
    # neuer media-Stand = letzte Tage + noch offene Uploads + neue Videos, als ein Commit ohne Vorgaenger
    sh("git", "fetch", "-q", "--depth", "1", "origin", "+refs/heads/media:refs/remotes/origin/media"); old = sh("git", "rev-parse", "refs/remotes/origin/media")
    cutoff = (today - datetime.timedelta(days=KEEP_DAYS - 1)).isoformat(); pending = {i["file"].split("/")[-1] for i in queue if not i.get("uploaded")}
    tree = [l for l in sh("git", "ls-tree", old).splitlines() if l.split("\t")[1] not in new and (l.split("\t")[1][:10] >= cutoff or l.split("\t")[1] in pending)]
    if dry: print("bleibt:", [l.split("\t")[1] for l in tree], "\nneu:", list(new), "\ncommit:", add); return
    tree += [f"100644 blob {sh('git', 'hash-object', '-w', p)}\t{n}" for n, p in new.items()]
    t = sh("git", "mktree", input="\n".join(tree) + "\n")
    commit = sh("git", "-c", "user.name=bot", "-c", "user.email=bot@users.noreply.github.com", "commit-tree", t, "-m", f"media {today}")
    sh("git", "push", "-q", f"--force-with-lease=refs/heads/media:{old}", "origin", f"{commit}:refs/heads/media")
    json.dump(queue, open("queue.json", "w"), indent=2, ensure_ascii=False); json.dump(dedupe(topics), open("system/topics.json", "w"), indent=2, ensure_ascii=False)
    sh("git", "add", *add); sh("git", "commit", "-qm", f"queue {today}"); sh("git", "pull", "-q", "--rebase", "--autostash", "origin", "main"); sh("git", "push", "-q", "origin", "HEAD:refs/heads/main")
    print(json.dumps(out, indent=2, ensure_ascii=False))
if __name__ == "__main__": main()
