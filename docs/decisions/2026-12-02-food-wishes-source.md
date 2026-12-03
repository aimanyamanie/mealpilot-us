# Food Wishes (Chef John): video choice and written-recipe source (2026-12-02)

Food Wishes is the third creator. The cap is 6 creators and 100 recipes per
creator (Aiman, 2026-12-01).

## Written recipes

- Videos since about November 2019 link only to Allrecipes. Allrecipes is
  blocked for Claude's web fetch tool, and we don't work around the block.
- Chef John's blog, foodwishes.blogspot.com, carries the full ingredient list
  with amounts in each post up to the end of October 2019. Later posts only
  link to Allrecipes.
- The blog's `/search` page is disallowed by its robots.txt. Its public post
  feed (`/feeds/posts/default?alt=json`) is allowed, and it returns every post
  (3,024) with its text and the embedded YouTube video ID.
- `pipeline/data/fw/` (gitignored) holds:
  - the feed pages
  - `blogposts.json`
  - `blog/<video_id>.txt`: one plain-text post per video, given to the helpers
    as the written recipe.
- Amounts from the post use `amount_source: creator_recipe` with the post URL.

## Video choice

- We listed the channel's 300 most-viewed long-form videos (TranscriptAPI,
  sort=popular, 10 credits). Indexing script: `pipeline/list_channel_videos.py`.
- Excluded (33):
  - compilations
  - technique clips (peeling garlic, flipping food, reheating pizza)
  - channel intro and gardening
  - multi-part videos
  - videos posted after 2019, which have no amounts on the blog
- 267 videos remain. Food Wishes takes the top 100 by views:
  - FW1: ranks 1–50
  - FW2: ranks 51–103, less 3 videos whose blog post has no amounts (Salisbury
    steak 2020, State Fair lemonade 2020) or no post (red beans and rice)
- 98 of the top 100 videos match a blog post by embedded video ID. The other
  2 were matched by title or dropped.
