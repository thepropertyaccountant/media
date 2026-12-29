# $250 offer campaign, January to March 2027

Asked for by Felix on 30 December 2026. New clients, $250 off the first year's
fees, one offer running to 31 March 2027. He boosts these himself.

`plan.json` has ten entries: five feed images, each followed two days later by the
same thing as a reel. Each goes out at about 7pm on its `date` in place of that
evening's daily reel, exactly as made: do not restyle or reword. Nothing here goes
out on any other date. If a date is missed, tell Felix; do not catch up later.

- `file`: what to publish. `cover`: the reel's cover image. `story`: the 9:16
  version that goes up as a story exactly 16 hours after the post went live.
- After publishing, set `posted_at` (UTC, ISO, the time it went live), `media_id`
  and `permalink`, and push straight away. The story task reads them from here.
- Stories are published by a separate task. It does not write to this repository.
