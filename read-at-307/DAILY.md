# Read at 3:07: daily run
The owner approved one new public Short a day on Read at 3:07 (channel UCo879Eh9wWOrNfGRaa8x77g) with no review. Nothing else: no other channel, no edits or deletions of videos already up, no comments, no purchases, no settings changes. Work only inside read-at-307/.

## 1. Post first
- If POSTED.md already has a row for today (America/Los_Angeles date), skip to step 2. If the queue is empty, do step 2 first, then come back.
- Upload the first QUEUE.md video with the Zapier action YouTubeV4CLIAPI / upload_video, connection 0223849b-d37f-8f79-9f23-6478ec396c2b: title and description from the story json, video = https://raw.githubusercontent.com/yasminexlazrak/your-stuff-hates-you/<commit>/read-at-307/<video>, privacy_status public, made_for_kids false, notify_subscribers true, default_language en, default_audio_language en.
- Success = the result holds a video id. Add it to POSTED.md, remove the QUEUE.md row, delete that mp4, commit, push to main at once.
- Error 429: wait 10 minutes and try again, at most 3 tries in total. Any other or unclear error: run find_channel (same connection, no params) once. If its videoCount is higher than the number of rows in POSTED.md, treat it as posted and do not upload again.
- Never upload the same file twice. Use as few Zapier calls as possible.

## 2. Make the next story
- Run `bash ../setup.sh` once. Write stories/NNN-slug.json like 001-locked-out.json, preview with `python3 make.py stories/NNN-slug.json test` and look at /tmp/r307.png, then render to videos/NNN-slug.mp4.
- 14 to 22 messages, 28 to 50 seconds, each message under 60 characters. Hook in the first two messages, one real turn halfway, and a last line that changes what you thought was happening. Every message is sent at 3:07.
- Title: one or two short sentences that state the impossible thing, like the ones in POSTED.md. Description: a question, then "Fictional story written for this channel. Voices are AI." and up to 3 hashtags.
- Mix it up: eerie, funny and touching. Change contact, seed and voices each time (kokoro: am_michael, am_puck, am_onyx, af_heart, af_bella, af_nicole, bf_emma, bm_george). Sounds: doorbell, knock, buzz, creak, hit; put "<" in front to play it before the message.
- Creepy is fine, harm is not: no gore, suicide or self-harm, sexual content, danger to children, real people, brands, or claims that a story is true. Never copy a story from anywhere.
- Spoken text (last field) uses plain words and full punctuation, because the audio can't be heard before posting.
- Video under 15 MB. Keep IDEAS.md at 8 or more. Commit and push to main. If the queue already holds 3 or more, make none.

## 3. Report
Two or three lines: the link that went up, what is next, any problem in plain words.
