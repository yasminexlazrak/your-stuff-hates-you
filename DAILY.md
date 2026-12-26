# Daily run
The owner approved one new public Short a day on Your Stuff Hates You (channel UCD3fxFLJIaAL9YkaSBs1-KA) with no review. Nothing else is approved: no other channel, no deletions, no comments, no purchases, no settings changes.

## 1. Post first
- If POSTED.md already has a row for today (America/Los_Angeles date), skip to step 2.
- Take the first QUEUE.md row whose date has come. Upload with the Zapier action YouTubeV4CLIAPI / upload_video, connection 0249660a-73b0-8f45-975f-016e3788136d: title, description, video = https://raw.githubusercontent.com/yasminexlazrak/your-stuff-hates-you/<commit>/videos/<file>, privacy_status public, made_for_kids false, notify_subscribers true, default_language en, default_audio_language en.
- Success = the result holds a video id. Add the row to POSTED.md, take it out of QUEUE.md, delete that mp4 from videos/, commit, push to main at once.
- Error 429: wait 10 minutes and try again, at most 3 tries in total. Any other or unclear error: run find_channel (same connection, no params) once. If its videoCount is higher than the number of rows in POSTED.md, treat it as posted, do not upload again, and say so.
- Never upload the same file twice. Keep Zapier calls to the fewest possible: the plan has a monthly limit.

## 2. Make the next episode
- Follow README.md. Use the top idea in IDEAS.md that fits the date, or a better new one. Check POSTED.md, QUEUE.md and episodes/ so nothing repeats.
- Look at every still in sheet.png and at 6 frames of the finished video. Fix cut-off, overlapping or wrong drawings before saving. Check it is 15 to 27 s, 1080x1920, with sound.
- Be honest that audio cannot be heard: use simple words the voice model reads correctly, no odd spellings.
- Save as videos/NNN-slug.mp4 under 12 MB, add a QUEUE.md row, keep IDEAS.md at 8 or more ideas, commit and push to main.
- If the queue already holds 3 or more episodes, make none.

## 3. Report
Two or three lines: the link that went up, what is next, and any problem in plain words.
