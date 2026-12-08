Reel engine (new format). One-time per session: sh reel-engine/setup.sh
Render one reel: cd /tmp/w && ./rr.sh bNN 89NN specs/bank/rNNN.json bank/ugc-rNNN.mp4   (NNN = reel number; port must be free)
Output goes to reels/ugc-nNNN.mp4 in the repo. Spec files for all 90 reels are in specs/bank. Source clips are in ../ugc-engine/source.

## Saved template: "Workflotics reel template v1" (approved 3 Dec 2026)
Style: 16:9 hero-video look shrunk into the middle of a 9:16 frame, black above and below. Rotating presenters (clips 2 to 5), one-line captions (30 characters max), right panel scenes (chat, stats, ads, product images, websites), animated B-roll while a voiceover plays, motion graphics (ring, dots, sweep, chips, progress bar), purple glass theme. To reuse for Pixevon or Reclaivo: copy reel-engine, swap brand colours, logo, fonts, scene copy in template/index.html, source clips, voiceovers and spec lines. Do not change this folder; copy it.

## Editing style (saved 8 Dec 2026, applies to ALL businesses)
Plain 16:9 landscape, no black bars. Rotating UGC presenters (man more often), animated B-roll made in code during voiceover lines (chat, counters, bars, clocks, workflows), never sample videos or product images. One-line captions, about 30 characters, numbers written as digits. Motion graphics always on: ring, dots, sweep, chips, progress bar, right-panel scenes. Dark theme with one brand glow colour. Frame 0 is the thumbnail. Reuse existing ElevenLabs audio. For a new business: copy this folder, swap brand colours, logo, fonts, scene text and the supplied UGC clips.
