# Daily report
Read only. Never upload, edit, delete or comment. Use at most 2 Zapier calls on a normal day: the plan has a monthly limit.

All calls: Zapier read action YouTubeV4CLIAPI / _zap_raw_request, tool_name youtube_make_api_get_request, connection 0249660a-73b0-8f45-975f-016e3788136d, fail_on_errors "true", params url and querystring.
1. https://www.googleapis.com/youtube/v3/channels with part "snippet,statistics", id = the channel ids in STATS.json joined by commas, fields "items(id,snippet/title,statistics(viewCount,subscriberCount,videoCount))".
2. https://www.googleapis.com/youtube/v3/videos with part "statistics,contentDetails", id = every id under "known" plus new ids from POSTED.md and read-at-307/POSTED.md (up to 50 a call), fields "items(id,statistics(viewCount,likeCount,commentCount),contentDetails/duration)".
3. Only if a channel's videoCount went up and the new video is not known: https://www.googleapis.com/youtube/v3/playlistItems with part "contentDetails,snippet", maxResults 10, playlistId = the channel id with its first two letters UC changed to UU, fields "items(contentDetails,snippet/title)".

Channel view totals lag by a day or more, so add up the videos' own views.

Add today's entry to STATS.json (same shape), keep "known" up to date, commit and push to main.

Monetization goals per channel (YouTube Help, checked 2026-12-27):
- First level, fan features: 500 subscribers, 3 public uploads in 90 days, and 3,000 watch hours on long videos in a year OR 3 million Shorts views in 90 days.
- Ad money: 1,000 subscribers and 4,000 watch hours on long videos in a year OR 10 million Shorts views in 90 days. Shorts Feed views do not add watch hours.
- Also needed: 2-Step Verification, advanced features, no strikes, and original, non-repetitive videos.
Watch hours can't be read this way: say so and point to YouTube Studio > Earn.

## What to write
Plain words, under 250 words:
1. A table, one row per channel: videos posted since the last report, views (and change), subscribers (and change), % of the way to 500 subscribers and to 3 million Shorts views.
2. New videos since the last report, with links and views. Say plainly if a planned video did not go up.
3. Best video and one thing it teaches.
4. An honest line on how close monetization is. Never predict a date from a few days of numbers.
5. Anything Yasmine must do, with the exact step. Skip it if nothing.
