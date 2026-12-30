# Glow Guess: daily run
The owner approved 3 public Shorts and 1 public long video every day on this channel (@glowguessgames, UCtX4YYg-Yu3gf-DxVJxYqSw) with no review. Nothing else: no other channel, no edits or deletions of videos already up, no comments, no purchases, no settings changes. Work only inside glow-guess/. Everything is free: no paid services, no Zapier.

1. `bash setup.sh`. If PENDING.md exists, post those videos first. Read POSTED.md and the last 4 files in episodes/ (they show every game type).
2. Write 4 new episode files, numbered on from the last: 3 with "shape":"short", 1 with "shape":"long". Check each: `python3 make.py episodes/NNN-slug.json check`. It rejects repeated puzzles, unknown emojis and wrong sums. Emoji names are the keys in node_modules/@iconify-json/fluent-emoji/icons.json.
3. Preview one batch of frames: `python3 make.py episodes/NNN-slug.json preview 4,20,35` (makes pv_*.jpg). Look at them, fix once.
   Then `python3 make.py episodes/NNN-slug.json voice`: it prints every spoken line. If it prints CHECK LINE and the heard words are really different, reword that text. If the title words on the opening screen read badly out loud, add "say_hook":"Emoji math! Can you solve all four?" to the file.
4. Render one after another in the background with nohup: about 75 seconds a Short, 15 to 20 minutes a long video. Results go to videos/ (not committed). Check a contact sheet of each finished video.
5. Host all of them in one call from the repository root: `bash host.sh glow-guess-media glow-guess/videos/NNN-*.mp4`.
6. Post with ../POSTING.md. Description = the "description" text, a blank line, (long videos: the lines of episodes/NNN.chapters.txt and a blank line), the line "Voice is AI.", then "tags". AI question: "Yes" (the voice is AI): `details(title, desc, true)`. Slots for this channel, Mac time: Shorts 3:00 PM, 6:00 PM, 9:00 PM; long video 7:00 PM. If a slot has passed, use tomorrow's free one; never more than 3 Shorts and 1 long on one date.
7. Add each scheduled video to POSTED.md, commit episodes/ and POSTED.md, push to main.
8. Report in three lines: what is scheduled and when, anything missing, any step the owner must do.

## This channel is on another Google account
It belongs to yasminelazrak174@gmail.com. Open https://www.youtube.com/channel_switcher?authuser=1&next=%2Faccount&feature=settings , wait up to 25 seconds for the `ytd-account-item-renderer` options, click "Glow Guess", then open https://studio.youtube.com/channel/UCtX4YYg-Yu3gf-DxVJxYqSw/videos/short . If that says no permission, use the AccountChooser link from POSTING.md and pick yasminelazrak174@gmail.com. The page must say "Glow Guess" on the left before every upload. Bubble Snitch is on the same account: never touch it.

## Making it worth watching
- Every video from episode 017 on has a spoken host (the owner asked for this on 2026-12-28). make.py adds it by itself: opening, questions, answers, round names and ending, with the music dipping under it. Always the same free voice (HOST in speak.py, engine Supertonic 3), so the channel has one host. The owner hated the first one (Pocket TTS) as not human enough: never go back to it. Never post a video without it, and never use a paid voice service. A new game type needs its spoken answer added in scene() in make.py.
- Each day needs its own idea, not a reshuffle: a theme (food, space, animals, jobs, sports, school, holidays, travel), a new mix of games, and a title that says something specific. No two Shorts of the same type on one day. Every fourth day or so, invent a new game type in games.py in the same glass look.
- Types and item order: rebus [ANSWER,[2-3 emojis],seconds] · odd [common,odd,cols,rows,seconds] · memory [[emojis],index that vanishes,look s,answer s] · math [[rows],answer,seconds], last row ends in "?" · next [[sequence],[3 options],right index,seconds] · count [target,[others],how many,cols,rows,seconds] · pick [emoji,TEXT,emoji,TEXT,seconds] (would you rather) · shadow [emoji,ANSWER,seconds] (name it from its dark shape; pick emojis with a clear outline) · follow [prize emoji, cover emoji, covers 3 to 5, swaps, seconds a swap, answer seconds] (shell game: follow the prize under shuffling covers; covers must hide it; first used in 021).
- Rebuses must be real words or sayings that most people know, and the emojis must sound or look like the parts. Say it out loud; if it needs explaining, drop it.
- Easy first, hard last. Shorts: 4 to 7 puzzles, 30 to 50 seconds, tall grids up to 7 columns and 8 rows. Long: 5 or 6 rounds, 35 to 50 puzzles, 5 to 8 minutes, wide grids up to 10 by 5.
- Look and font are approved by the owner (bubbly blue Fredoka text, iPhone-glass panels, soft pastel background). Don't change them.
- No brands, real people, copied characters, songs or logos. Never "made for kids". No fake claims like "99% fail".
- Titles under 60 characters. If time or usage runs short, post fewer videos and say how many. Never post something broken.
- Read the newest entry in ../reports/STATS.json and lean toward the game types that get the most views.
