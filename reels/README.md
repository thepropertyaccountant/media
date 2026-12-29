# Reels

Short vertical videos: an illustration drifting behind large words, with
music made by the build script. One a day from 3 January 2027, to reach people
who do not follow the account yet. 88 are written, enough to about 10 April (the ten campaign dates in `campaign/plan.json` have no
ordinary reel). After four
weeks (30 January) Felix decides from the results whether to stay daily.

## Queue

`scripts.json`, in order. A run takes the first entry whose `posted_at` is
null and whose dates fit: `python3 reels/build.py --next` prints it. When there is
none, it posts nothing and says so. The order in the file is the running order; the
ids are only names.

- `from`, `until`: some reels are tied to a tax date and only run between them.

- `kind`: `pain` (problem, why, fix, better life), `13` (explained like you're
  13), `short` (one hook, one answer). Three formats on purpose, so the weekly
  review can compare them.
- `beats`: one screen each. `*asterisks*` mark the accent words.
- `caption`: finished, with the general-information line and five hashtags.
- `verify`: what the reel states and where to confirm it.
- `photo`: null for an illustration, or a file name in `reels/photos/`. Only use
  photos Felix took or has a licence for. JPEG, portrait works best.

## Building

    python3 reels/build.py r01 /tmp/reels

Install the brand fonts first (BUILD.md section 1). Needs ffmpeg and
Playwright. Look at several frames before posting:

    ffmpeg -i /tmp/reels/r01-*.mp4 -vf "fps=1/3,scale=270:-1,tile=8x1" -frames:v 1 check.jpg

## Rules

BUILD.md's one hard rule applies: every figure and rule on screen or in the
caption is confirmed against Inland Revenue in the run that posts it. If one has
moved, change the beat and the caption in `scripts.json` and rebuild. If it
cannot be confirmed, leave that reel and take the next one.

Never post the same reel twice. Before retrying a failed publish, read the
account's recent posts and make sure it did not go out.

## Publishing

Copy the MP4 to `reels/out/`, commit and push, then use Windsor's
create_video_post with one of these as `video_url`, in this order:

1. https://cdn.jsdelivr.net/gh/thepropertyaccountant/media@COMMIT/reels/out/FILE.mp4
   (COMMIT is the full hash just pushed. It serves the right video type.)
2. https://raw.githubusercontent.com/thepropertyaccountant/media/main/reels/out/FILE.mp4

Then set `posted_at` (UTC, ISO) and `media_id`, commit and push.

## Weekly numbers

On Sunday evening, after posting, the run writes the week's results to
`reels/results.csv` (create it if missing): one line per post published in the
last 30 days, replacing older lines for the same post. Columns: media_id,
published (Auckland time), format (reel or carousel), id, kind, slot, views,
reach, likes, comments, saves, shares, follows, average watch seconds, boosted
(yes, no or unknown), followers that day. Leave a value empty if Instagram does not
give it; never estimate. Windsor's plan only looks back 30 days, so this file is
the only long record.
