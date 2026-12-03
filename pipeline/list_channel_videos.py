"""Page a channel's Videos tab (sort=popular) via TranscriptAPI; 1 credit per page.
usage: python list_channel_videos.py <channel> <pages> <out.json>"""
import json, sys, time, requests
from db import env
API = "https://transcriptapi.com/api/v2/youtube/channel/videos"
ch, pages, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
H = {"Authorization": f"Bearer {env('TRANSCRIPT_API_KEY')}"}
rows, cont = [], None
for p in range(pages):
    params = {"sort": "popular", "tab": "videos"}
    params.update({"continuation": cont} if cont else {"channel": ch})
    for a in range(4):
        r = requests.get(API, headers=H, params=params, timeout=60)
        if r.status_code != 408: break
        time.sleep(3)
    if r.status_code != 200:
        print("page", p, "HTTP", r.status_code, r.text[:200]); break
    d = r.json()
    for v in d.get("results", []):
        rows.append({k: v.get(k) for k in ("videoId", "title", "lengthText", "viewCountText", "publishedTimeText", "members_only")})
    cont = d.get("continuation_token")
    print("page", p, len(d.get("results", [])), "has_more", d.get("has_more"))
    if not d.get("has_more"): break
json.dump(rows, open(out, "w"), indent=1)
print("rows", len(rows))
