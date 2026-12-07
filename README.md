# Gerald auto-poster

Posts the next video in `queue.json` to Instagram twice a day (GitHub Actions, see `.github/workflows/post.yml`), with a caption and a first comment.

- **Pause:** Actions tab → "Post next Gerald reel" → ⋯ → Disable workflow.
- **What's been posted:** `posted.json` (failures are listed there too).
- **Add videos:** drop the .mp4 in `videos/`, add an entry to `queue.json`.
- **Secrets needed:** `IG_TOKEN` (Instagram long-lived token, lasts 60 days) and `IG_USER_ID`.
