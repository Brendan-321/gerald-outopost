"""Posts the next video in queue.json as an Instagram Reel, then adds the first comment.

Runs in GitHub Actions. Needs secrets IG_TOKEN (Instagram Login long-lived token)
and IG_USER_ID. Videos are served publicly from GitHub Pages (PAGES_BASE).
State lives in posted.json, which the workflow commits back after each run.
"""
import json, os, sys, time, urllib.parse, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

TOKEN = os.environ["IG_TOKEN"].strip().strip('"').strip("'")
USER = os.environ["IG_USER_ID"].strip()
# Instagram Login tokens start with "IG"; Facebook/unified-login tokens with "EAA"
API = ("https://graph.instagram.com/v23.0" if TOKEN.startswith("IG")
       else "https://graph.facebook.com/v23.0")
PAGES = os.environ["PAGES_BASE"].rstrip("/")
MIN_GAP_H = float(os.environ.get("MIN_GAP_HOURS", "4"))
SLOT_HOURS = (17, 0)
DRY = os.environ.get("DRY_RUN") == "1"


def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    if method == "GET":
        req = urllib.request.Request(f"{url}?{data.decode()}")
    else:
        req = urllib.request.Request(url, data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {path}: {e.code} {e.read().decode()[:400]}")


def load(path, default):
    try:
        return json.load(open(path))
    except FileNotFoundError:
        return default


def save_state(state):
    json.dump(state, open("posted.json", "w"), indent=1, ensure_ascii=False)


class Unreachable(Exception):
    pass


def post_one(item):
    video_url = f"{PAGES}/videos/{urllib.parse.quote(item['file'])}"
    try:
        with urllib.request.urlopen(urllib.request.Request(video_url, method="HEAD"), timeout=30) as r:
            ok = r.status == 200
    except Exception:
        ok = False
    if not ok:                               # hosting problem, not this video's fault: retry next run
        raise Unreachable(video_url)
    if DRY:
        print("token starts with", TOKEN[:3], "length", len(TOKEN), "-> using", API)
        me = call("GET", USER, fields="username")
        print("token OK, can read account", me.get("username"), "id", USER)
        try:
            d = call("GET", "debug_token", input_token=TOKEN).get("data", {})
            exp = d.get("data_access_expires_at") or d.get("expires_at")
            print("token expires_at:", d.get("expires_at"), "data_access_expires_at:",
                  d.get("data_access_expires_at"), "scopes:", d.get("scopes"))
            if d.get("expires_at"):
                print("expires:", datetime.fromtimestamp(d["expires_at"], timezone.utc).isoformat()
                      if d["expires_at"] else "never")
        except Exception as e:
            print("could not read token expiry:", e)
        print("DRY RUN, would post", video_url)
        return "dry-run"
    c = call("POST", f"{USER}/media", media_type="REELS", video_url=video_url,
             caption=item["caption"], share_to_feed="true", is_ai_generated="true")
    cid = c["id"]
    for _ in range(30):                      # wait up to ~10 min for processing
        time.sleep(20)
        st = call("GET", cid, fields="status_code,status").get("status_code")
        if st == "FINISHED":
            break
        if st in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {cid} status {st}")
    else:
        raise RuntimeError(f"container {cid} never finished processing")
    media_id = call("POST", f"{USER}/media_publish", creation_id=cid)["id"]
    try:
        call("POST", f"{media_id}/comments", message=item["comment"])
    except RuntimeError as e:                # the post is live; a missing comment is not fatal
        print("comment failed:", e)
    return media_id


def main():
    queue = load("queue.json", [])
    state = load("posted.json", {"posted": [], "failed": []})
    done = {p["file"] for p in state["posted"]} | {f["file"] for f in state["failed"]}
    if state["posted"] and not DRY and os.environ.get("FORCE") != "1":
        now = datetime.now(timezone.utc)
        # most recent posting slot (17:00 and 00:00 UTC = 19:00 / 02:00 SAST)
        slot = max(now.replace(hour=h, minute=0, second=0, microsecond=0) - timedelta(days=d)
                   for h in SLOT_HOURS for d in (0, 1)
                   if now.replace(hour=h, minute=0, second=0, microsecond=0) - timedelta(days=d) <= now)
        last = datetime.fromisoformat(state["posted"][-1]["at"])
        gap = (now - last).total_seconds() / 3600
        if last >= slot:
            print(f"slot {slot:%Y-%m-%d %H:%M} UTC already filled, nothing to do")
            return
        if gap < MIN_GAP_H:
            print(f"slot {slot:%H:%M} open but last post only {gap:.1f}h ago, waiting")
            return
        print(f"filling slot {slot:%Y-%m-%d %H:%M} UTC (last post {gap:.1f}h ago)")
    pending = [q for q in queue if q["file"] not in done]
    if not pending:
        print("queue empty, nothing to post")
        return
    for item in pending[:2]:                 # if one fails, try the next once
        try:
            mid = post_one(item)
            print("posted", item["file"], mid)
            if not DRY:
                state["posted"].append({"file": item["file"], "media_id": mid,
                                        "at": datetime.now(timezone.utc).isoformat()})
                save_state(state)
            return
        except Unreachable as e:
            sys.exit(f"video hosting not reachable ({e}); nothing recorded, will retry next run")
        except Exception as e:
            print("FAILED", item["file"], e)
            if DRY:
                sys.exit("dry run failed; nothing recorded")
            if "access token" in str(e).lower() or "OAuthException" in str(e):
                save_state(state)
                sys.exit("token problem, stopping")   # don't burn the queue on a dead token
            state["failed"].append({"file": item["file"], "error": str(e)[:300],
                                    "at": datetime.now(timezone.utc).isoformat()})
            save_state(state)
    sys.exit(1)


if __name__ == "__main__":
    main()
