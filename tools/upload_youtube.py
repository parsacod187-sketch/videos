import json, os, sys, time, datetime, traceback
sys.path.insert(0, ".")
from system.qc import check
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

CFG = json.load(open("system/config.json"))
today = datetime.date.today().isoformat()
now = datetime.datetime.utcnow().isoformat(timespec="seconds") + "Z"
status = json.load(open("status.json")) if os.path.exists("status.json") else {"runs": [], "events": []}
q = json.load(open("queue.json"))
limit = CFG["limits"]["max_youtube_uploads_per_day"]
done_today = sum(1 for i in q if i.get("uploaded_at", "").startswith(today))

def log(level, msg):
    print(level, msg); status["events"].append({"t": now, "level": level, "msg": msg})

def save():
    status["events"] = status["events"][-200:]; status["runs"] = status["runs"][-60:]
    json.dump(q, open("queue.json", "w"), indent=2, ensure_ascii=False)
    json.dump(status, open("status.json", "w"), indent=2, ensure_ascii=False)

pending = [i for i in q if not i.get("uploaded") and not i.get("failed")]
failures = 0; uploaded = 0
if pending:
    creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                        scopes=["https://www.googleapis.com/auth/youtube.upload"])
    yt = build("youtube", "v3", credentials=creds)
for item in pending:
    if done_today + uploaded >= limit:
        log("info", "Tageslimit erreicht"); break
    try: errs = check(item["file"], item.get("kind", "shorts"))
    except Exception as e: log("error", f"QC-Pruefung nicht moeglich: {e}"); failures += 1; continue
    if errs:
        item["failed"] = "QC: " + "; ".join(errs); failures += 1; log("error", f"{item['file']} abgelehnt: {item['failed']}"); continue
    body = {"snippet": {"title": item["title"][:100], "description": item.get("description", ""), "tags": item.get("tags", []), "categoryId": "22"},
            "status": {"privacyStatus": item.get("privacy", "public"), "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
    if item.get("publish_at") and item["publish_at"] > (datetime.datetime.utcnow() + datetime.timedelta(minutes=5)).isoformat(timespec="seconds") + "Z":  # geplante Zeit schon vorbei: sofort oeffentlich
        body["status"]["privacyStatus"] = "private"; body["status"]["publishAt"] = item["publish_at"]
    for attempt in range(1, 4):
        try:
            req = yt.videos().insert(part="snippet,status", body=body,
                                     media_body=MediaFileUpload(item["file"], mimetype="video/mp4", resumable=True, chunksize=8 * 1024 * 1024))
            resp = None
            while resp is None: _, resp = req.next_chunk()
            item.update(uploaded=True, video_id=resp["id"], uploaded_at=now); uploaded += 1
            log("ok", f"hochgeladen: {item['file']} -> {resp['id']}"); break
        except Exception as e:
            log("warn", f"Versuch {attempt} fuer {item['file']} fehlgeschlagen: {type(e).__name__}: {str(e)[:200]}")
            if "quotaExceeded" in str(e) or "uploadLimitExceeded" in str(e): attempt = 3; 
            if attempt == 3: item["failed"] = str(e)[:300]; failures += 1; break
            time.sleep(20 * attempt)
status["runs"].append({"t": now, "pending": len(pending), "uploaded": uploaded, "failed": failures})
save()
print("done", uploaded, "failed", failures)
sys.exit(1 if failures else 0)
