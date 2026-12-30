# Read at 3:07: daily run
The owner approved 3 public Shorts and 1 public long video a day on this channel (UCo879Eh9wWOrNfGRaa8x77g) with no review. Nothing else: no other channel, no edits or deletions of videos already up, no comments, no purchases, no settings changes. Work only inside read-at-307/.

1. Read ../POSTING.md, POSTED.md, QUEUE.md, IDEAS.md. Post what is waiting in QUEUE.md first; it counts toward the day.
2. Run `bash setup.sh` in this folder. The owner rejected robotic voices and drawn backgrounds: always use make.py here (real Minecraft footage, iMessage look, free natural voices). Never use old/make_kokoro.py. Write each story as stories/NNN-slug.json like 002-five-guests.json and 003-wrong-wedding-dress.json. A message is [who, text, optional spoken text]; who is me, them or time; "..." shows typing dots. Voices: nate, drew, cole (male), mia, june, tess (female), with speed 1.0 to 1.1, and a different pair each time. Music: creepy, sneaky or tense. Preview with `python3 make.py stories/NNN-slug.json --stills 6,20` and look at cache/*.jpg, then run it without --stills (about 3 minutes a Short) to get videos/NNN-slug.mp4. Render one at a time in the background. If it prints CHECK LINE and the heard words are really different, reword that line.
3. Target since 2026-12-27, to save the owner's usage and favour quality: 2 Shorts a day, plus 1 long video on Wednesdays and Saturdays only. The 3 Shorts and 1 long in the approval above are a ceiling, not a goal. Shorts: 14 to 22 messages, 28 to 50 seconds. Long: put "long": true in the json, 110 to 180 messages, 3:10 to 6 minutes, one full story with several turns, not filler.
4. Every story: hook in the first two messages, a real turn halfway, a last line that changes what you thought was happening. Messages under 60 characters, the first one stamped 3:07 AM by itself. Titles are one or two short sentences that state the impossible thing. Description: a question, then the same fictional/AI voice line and the full gameplay credit as in 002-five-guests.json (the credit is a licence condition, never leave it out), and up to 3 hashtags.
5. Mix eerie, funny, family drama, revenge and touching. Change contact names each time. Write numbers in the spoken text as words. The audio can't be heard before posting, so keep lines plain and well punctuated.
6. Creepy is fine, harm is not: no gore, suicide or self-harm, sexual content, danger to children, real people, brands, or claims that a story is true. Never copy a story from anywhere, and never reuse an idea from POSTED.md.
7. Quality comes first. If time or usage runs short, post fewer videos and say how many.
8. Add the subscribe card to every finished video: read ../FOLLOW.md, then from the repository root `python3 cta.py r307 in.mp4 out.mp4 "line one" "line two"`. The one file outside this folder you may run, not change. Make what is marked PROMISED in IDEAS.md first. Then run `bash host.sh read-at-307-media read-at-307/videos/NNN-*.mp4` (instead of pushing mp4s to main), then post the printed links with ../POSTING.md, answer "Yes" to the AI question. Commit stories and POSTED.md to main after each post. Keep IDEAS.md at 12 or more.
9. Report in three lines: what is scheduled and when, anything missing, any step the owner must do.

If the date is already full in POSTED.md or Studio, prepare the next date instead. Studio usually opens this channel directly; it says "Read at 3:07" on the left.

## Spend as little usage as possible
- Write the day's stories in one go, preview each once, fix once, render once. No web research, no extra agents, no long write-ups.
- Before writing, read the newest entry in ../reports/STATS.json and lean toward what gets the most views: hook, theme, title style.
- Shorts at 5:00 PM and 11:00 PM. A long video goes at 9:30 PM.
- If Studio says "no permission" and the account chooser doesn't help: on youtube.com click the avatar, "Switch account", "Read at 3:07", then open Studio again (worked 2026-12-28).
- If Studio still says "no permission" right after that switch, open https://studio.youtube.com/ (no channel in the link) and wait for it to load, then the channel link works (2026-12-30).
