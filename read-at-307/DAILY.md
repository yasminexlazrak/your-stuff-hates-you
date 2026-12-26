# Read at 3:07: daily run
The owner approved 3 public Shorts and 1 public long video a day on this channel (UCo879Eh9wWOrNfGRaa8x77g) with no review. Nothing else: no other channel, no edits or deletions of videos already up, no comments, no purchases, no settings changes. Work only inside read-at-307/.

1. Read ../POSTING.md, POSTED.md, QUEUE.md, IDEAS.md. Post what is waiting in QUEUE.md first; it counts toward the day.
2. Run `bash ../setup.sh`. Write each story as stories/NNN-slug.json like 001-locked-out.json, preview with `python3 make.py stories/NNN-slug.json test`, look at /tmp/r307.png, then render to videos/NNN-slug.mp4. Render one at a time, in the background with a long timeout: a long video takes 15 to 25 minutes. (/tmp/r307.wav is shared, so never run two at once.)
3. Target since 2026-12-27, to save the owner's usage and favour quality: 2 Shorts a day, plus 1 long video on Wednesdays and Saturdays only. The 3 Shorts and 1 long in the approval above are a ceiling, not a goal. Shorts: 14 to 22 messages, 28 to 50 seconds. Long: put "long": true in the json, 110 to 180 messages, 3:10 to 6 minutes, one full story with several turns, not filler.
4. Every story: hook in the first two messages, a real turn halfway, a last line that changes what you thought was happening. Messages under 60 characters, always sent at 3:07. Titles are one or two short sentences that state the impossible thing. Description: a question, then "Fictional story written for this channel. Voices are AI." and up to 3 hashtags.
5. Mix eerie, funny and touching. Change contact, seed and voices each time (kokoro: am_michael, am_puck, am_onyx, af_heart, af_bella, af_nicole, bf_emma, bm_george). Sounds: doorbell, knock, buzz, creak, hit; "<" in front plays it before the message. The last field is the spoken text, with plain words and full punctuation, because the audio can't be heard before posting.
6. Creepy is fine, harm is not: no gore, suicide or self-harm, sexual content, danger to children, real people, brands, or claims that a story is true. Never copy a story from anywhere, and never reuse an idea from POSTED.md.
7. Quality comes first. If time or usage runs short, post fewer videos and say how many.
8. Post with ../POSTING.md, answer "Yes" to the AI question. Commit and push to main after each finished video and each post. Keep IDEAS.md at 12 or more.
9. Report in three lines: what is scheduled and when, anything missing, any step the owner must do.

## Spend as little usage as possible
- Write the day's stories in one go, preview each once, fix once, render once. No web research, no extra agents, no long write-ups.
- Before writing, read the newest entry in ../reports/STATS.json and lean toward what gets the most views: hook, theme, title style.
- Shorts at 5:00 PM and 11:00 PM. A long video goes at 9:30 PM.
