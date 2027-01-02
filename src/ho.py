import sys
done,eta=sys.argv[1],sys.argv[2]
open('/home/claude/grade1-handoff.md','w').write(f'''# Grade 1 (53 lessons) handoff

Started Jan 1 2027. Fady asked "now do grade 1 kolo". Plan: build every video + 1 thumbnail, he reviews, NOTHING is uploaded until he approves.

## Status ({eta})
1. Scripts, screen designs and music written for all 53 lessons.
2. Pictures made for 40 lessons. Missing for 13: 6.3 to 6.6, 7.1 to 7.6, S.1 to S.3. Google Flow showed "unusual activity" on Jan 1 about 6 PM, so picture making is paused until Fady says yes to continue (about 190 pictures).
3. Finished, checked, saved on F: {done}
4. Nothing is on YouTube or in the app yet for Grade 1.
5. Voice (about 15 to 19 min) + render (about 7 min) run one lesson at a time by themselves in Claude's cloud workspace.

## Where things are
- Finished: `F:\\Heavenly Visions\\Sunday School\\Grade 1\\Lesson X.Y` (video + Thumbnail X.Y.jpg). Raw picture packs: `Grade 1\\_source\\packs`.
- Scripts, prompts, designs, music: GitHub morcosfady/heavenly-visions, branch `g1-work` (folder src; gk8.json = picture prompts still to make).
- Cloud workspace: /root/g1 (NOTES.md first), one folder per lesson (/root/g11 ...). Start worker if stopped: `cd /root/g1; export HF_HUB_OFFLINE=1; nohup setsid bash master.sh >> master.log 2>&1 &`

## Lesson list notes
5.1 parts of the Bible, 5.2 inspired, 5.3 sower, 5.4 golden rule, 6.1S Paul, 6.2S twelve apostles, 6.3 Cana, 6.4 Red Sea, 6.5 David and Goliath, 6.6 Pachomius, 7.1 Passover and Pentecost, 7.2 withered hand, 7.3 seven feasts, 7.4 liturgy, 7.5 korban, 7.6 great feast, S.1 house blessing, S.2 Demetrius, S.3 gathered in His name.

## Gotchas
- White label papers need dark text. Keep stickers off faces. Halo only on Jesus. Recolor anything that looks like a rainbow.
- Verse card: coloured words are measured with their real font width (kit.py fixed), so words do not join.

## Next (after Fady approves)
Same release steps as Pre-K (see prek-handoff.md): upload and schedule, end screen + cards, 3 Shorts each, 2 playlists, app row, dashboard.
''')
