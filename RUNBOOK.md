# IMPORTANT (applies to every scheduled task that reads this file)
Old-style reels (numbers 29+) are RETIRED. Abyan approved the UGC style on 29 Nov 2026 and said: Claude makes all decisions, approve everything, never wait for him. Every run: schedule ONLY the next UGC reels (next entries of state.json ugc_order that are not in ugc_scheduled, NOT simply the next number: Abyan prefers the man reels so they alternate with the women; ugc_next is only a fallback, files reels/ugc-rNNN.mp4, captions tools/captions-ugc-bank.json) up to Publer's cap of 10, Mon to Sat 13:00 UTC, no auto_comment, no tap-the-link CTA. Several scheduled tasks read this file, so before creating any post check state.json (git pull first) and Publer so a reel is never scheduled twice. If fewer than 8 hosted (file exists in reels/) and unscheduled reels remain in ugc_order, run ugc-engine/bootstrap.sh and render the next ones in that order (python3 plan_bank.py N then ugc-engine/run6.sh rNNN). Report to Abyan briefly, starting with Abyan!, no em dashes, ending with a Your next task section.

# Workflotics reel automation runbook

Owner: Abyan (hello@workflotics.com). Goal: fully automatic reels to Instagram + LinkedIn via ZapierW (Publer). Abyan only checks occasionally. Never ask him questions, decide and act.

## Rules
- Reply/notes start with "Abyan!", never use em dashes, end messages with a separate "Your next task" section.
- Reels: educational, rotate every service (see topic_queue in state.json), about 1 in 4 promotes Workflotics. 9:16, 15 s max (build asserts 14.9), voice + SFX + soft music, no fade-in, frame 0 is the finished hook, say "ay eye" for AI, end text "Contact us to learn more.", no characters, safe zones respected (builder already does this).
- Caption: hook line, 3 or 4 numbered points, AI automation angle, small task, offer line, "Contact us to learn more.", max 5 hashtags, 1400 to 1600 chars. Style reference: tools/captions-batch1.json.
- Never mention residency. Never mention Reclaivo.
- Do not use auto_comment (Publer free plan refuses it). Tell Abyan he can add first comments manually.
- Save Zapier tasks: about 2 per reel (upload_media + create_post for both accounts together). Never retry a timed-out create_post blindly.

## Cadence
- Until 2 Dec 2026 (Zapier trial): 2 reels/day at 13:00 and 19:00 UTC (= UK in winter; use 12:00/18:00 UTC in BST).
- After: about 6 reels/week (e.g. Mon-Sat 13:00 UTC). Track Zapier task use against about 100/month.
- Keep up to 10 scheduled at once (Publer free limit). Min 1 minute between posts.

## Steps for a refresh run
1. Read state.json. Work out how many slots are free before 10 are queued; count from the last scheduled time forward.
2. `git pull`, then `bash tools/setup.sh` (installs deps, downloads kokoro models, copies builder to /home/claude/reels).
3. For each new reel: add a script to tts.py and a config to build.py (copy an existing reel's pattern and a scene*.js for a new topic), run `python3 build.py rN stills`, `python3 verify.py` to check centring, view a still, then `python3 build.py rN full`. Output /home/claude/reels/rN.mp4. Render several in parallel.
4. Copy mp4s to reels/ in this repo, commit, push to main. Note the commit hash.
5. For each reel: upload_media (upload_type=url, ONE url per call) with https://cdn.jsdelivr.net/gh/reclaivo/workflotics@<commit>/reels/<file>.mp4 (raw GitHub URLs are rejected). Then create_post: state scheduled, workspace_id and account_ids from state.json, media_ids, text = caption, scheduled_at ISO UTC.
6. Update state.json (scheduled list, next_reel_number, topic_queue), commit and push.
7. Create the next scheduled run (create_trigger) about 2 days before the queue empties, pointing at this runbook. Keep runs to twice a week.

## Brand images (owner approved for reels)
Real-photo style images live in brand-images/ (hero, ai-ad-videos, 3d-websites, voice-agents, workflow-automation, property-tours). Use them as backgrounds, cutaways or b-roll in future reels where the topic fits (e.g. voice agents reel uses the voice-agents card, 3D websites reel uses the 3d-websites card). Keep clear empty space top and bottom. Fetch via jsDelivr pinned to a commit like the mp4s.

## UGC bank (from 3 Dec 2026)
- Engine in ugc-engine/ (bank.py -> bank.json, 90 unique reels, Mon-Sat from 2026-12-03). Heavy frame dirs live only in /home/claude/ugc/work.
- Render next 6: cd /home/claude/ugc/work; start http.server 8765 there; python3 plan_bank.py N..N+5; ./run6.sh rNNN ... (about 10 min each).
- Copy S-rNNN.mp4 to reels/ugc-rNNN.mp4, write captions (tools/captions-ugc-wK.json, 1400-1600 chars, 5 hashtags, no em dashes, no tap-link CTA), push, then upload_media via jsDelivr pinned to commit and create_post (13:00 UTC, both accounts, no auto_comment).
- Publer max 10 scheduled at once. After bank ends (about 17 Mar 2027) remake earliest reels in the then-current style.

## Script safety rule (ElevenLabs credits)
Free plan credits refresh monthly. NEVER delete scripts. All voiceover texts live in ugc-engine/bank.py (VO dict, 15 lines per theme, 40 generated + 5 original). If credits run out, reuse the earliest lines already generated and recycle the bank instead of generating new ones. Keep old scripts forever.

## Fresh container recovery (the cloud container can be reset at any time)
Run ugc-engine/bootstrap.sh. It rebuilds frames, masks, cutouts and voiceover wavs from files saved in this repo (ugc-engine/source clips, ugc-engine/vo mp3s, img, assets.json). Then python3 plan_bank.py N..M and ./run6.sh rNNN as above. Voiceover lines were split from the ElevenLabs flow vpeaBoebbrHT5Y4Piluk (ugc-engine/splitvo.py); never regenerate them, just reuse the mp3s.
Captions for all 90 reels: tools/captions-ugc-bank.json (key ugc-rNNN; generated by tools/mk_caps_ugc_bank.py; r001-r006 hand written).

## Video ad mock-ups (Abyan's request, 3 Dec)
NOT a B-roll cutaway. Abyan wants his sample AI ad videos shown INSIDE a device mock-up (phone for vertical clips, browser window for widescreen clips) as a full scene, like the website mock-up, muted, with two floating product images. Scene type 'vid' in tpl5.html, planned by plan_bank.py for every reel whose number is divisible by 3 (set VIDN=1,2,3 to force other reels). Source clips: ugc-engine/vid/*.mp4, frames extracted to work/vframes by bootstrap.sh.

## Naming (Abyan, 3 Dec)
Never say 'AI ad videos' or 'AI product images' in on-screen text, website copy or videos. Say 'Premium product videos' and 'Premium product images' (and 'Premium websites'). Spoken lines in existing voiceover are unchanged.

## Website delivery rules (Abyan, 3 Dec) - ALWAYS follow
1. Website work comes first. When he reports a website problem, fix and deliver the full zip BEFORE any reel or video work.
2. Zip = the ENTIRE site with files at the TOP LEVEL (no wrapper folder like site3/). Never send only changed files.
3. Rename every changed or new asset (new -vN suffix, never reuse a name). Avoid words like ad, ads, chatbot in image file names (blockers and caches break them).
4. Before sending: run a missing-asset check (every /assets/... reference in html/css/js must exist in the zip), screenshot the home page desktop and mobile after scrolling, and confirm every tile image and the hero video load.
5. Videos rendered from the site assets must never reference a file that was renamed or deleted: re-render after any rename.
6. Captions show times as "2 AM", never spelled out. The hero video and website videos never show the word "AI".

## On-screen text rules (Abyan, 3 Dec) - ALWAYS follow
- Times, numbers, prices and similar are written the normal way on screen: "2 AM", "3 PM", "24/7", "10", "£3,000". Never spelled out ("two AM") in captions, titles or website copy. The voiceover still says them naturally.
- The word "AI" never appears in hero/website video text or captions.
- Captions are ONE line only (about 30 characters max), never 2 to 4 lines.
- Check every caption of every new video for these before sending.

## Recycling rule (3 Dec 2026)
New-format reel bank: 90 reels (ugc-nNNN.mp4), each different. Post in state.json ugc_order. After all 90 are posted (about 3 months), start again from reel 1 in the same order and reword the caption slightly each time (same facts, new wording and hashtags order). Never render in scheduled runs: only upload_media and create_post.

## Render on demand (new format)
Scheduled runs render only the reels they need. First: `sh reel-engine/setup.sh` (rebuilds /tmp/w, about 1 minute). Then per reel NNN (not yet in reels/): `cd /tmp/w && ./rr.sh bNNN 8900+NNN specs/bank/rNNN.json bank/ugc-rNNN.mp4` (about 80 s; run in background and wait), check one frame at 5 s, copy to reels/ugc-nNNN.mp4, commit and push BEFORE upload_media. Never mass-render.

## Landscape format (from 8 Dec 2026)
New reels are plain 16:9 (1280x720), NO black bars (rr.sh updated). Instagram adds its own bars in Reels and LinkedIn shows landscape natively. Reels scheduled up to 13 Dec (n012 n009 n014 n010 n018 n011 n020 n013 n024 n015) stay in the old black-bar format. Every later reel is rendered fresh in landscape; any old-format file for an unscheduled number was removed so it re-renders.

## New reel format and AI label (15 Dec 2026)

Abyan approved the Reel Studio v4.1 look (kit-archive/v4.1, sample Websites-scrolls-v4.1.mp4). The next batch is made in that format: real website scroll videos, website workflow and chatbot motion, no watermark ever visible.
AI label: Abyan wants posts labelled as AI generated so reach is not limited. Only check for a platform label option when actually scheduling posts. If the posting action has no such option, ignore it. Never write "AI" in the caption or on the video for this.
Save credits: do no extra checks outside scheduling.
