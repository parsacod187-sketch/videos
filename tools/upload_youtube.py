import json, os, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

MAX_PER_RUN = int(os.environ.get("MAX_PER_RUN", "6"))
creds = Credentials(
    None,
    refresh_token=os.environ["YT_REFRESH_TOKEN"],
    token_uri="https://oauth2.googleapis.com/token",
    client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"],
    scopes=["https://www.googleapis.com/auth/youtube.upload"],
)
yt = build("youtube", "v3", credentials=creds)
q = json.load(open("queue.json"))
done = 0
for item in q:
    if item.get("uploaded") or done >= MAX_PER_RUN:
        continue
    body = {
        "snippet": {
            "title": item["title"][:100],
            "description": item.get("description", ""),
            "tags": item.get("tags", []),
            "categoryId": "22",
        },
        "status": {
            "privacyStatus": item.get("privacy", "public"),
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": True,
        },
    }
    media = MediaFileUpload(item["file"], mimetype="video/mp4", resumable=True, chunksize=8 * 1024 * 1024)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    item["uploaded"] = True
    item["video_id"] = resp["id"]
    print("uploaded", item["file"], resp["id"])
    done += 1
json.dump(q, open("queue.json", "w"), indent=2, ensure_ascii=False)
print("done", done)
