---
title: "How I Built the Wild Isle 2026 Video With Python, FFmpeg, and My Own Cloned Voice"
description: "How 22 GB of scattered Aran Islands drone clips and phone videos turned into a 3-minute YouTube highlight film using contact sheets, JSON timelines, and a Colab L4 voice clone that had to learn Irish place names."
pubDate: 2026-12-17
pillar: community
tags:
  - "youtube"
  - "ffmpeg"
  - "python"
  - "voice-cloning"
  - "softball"
  - "community"
---

Every time we come back from a club tournament, the same thing happens. Everyone drops their best clips into a shared Google Drive folder, I copy my drone footage off the SD card, and then 22 GB of files sit untouched on a hard drive for six months because nobody has a spare Sunday to scrub through 500 videos in a timeline editor.

That was nearly the fate of **Wild Isle 2026**, the fifth annual Softball Connacht Munster weekend out on Inis Oírr in the Aran Islands. Fifty-plus players, a ferry out of Doolin, games under O'Brien's Castle, an Atlantic sea swim, and plenty of craic in Tigh Ruairí's.

Instead of opening a heavy video editor and stalling out after twenty minutes, I built a repeatable Python and FFmpeg workflow (plus a Google Colab GPU voice cloning step) to take the raw folder all the way to a finished YouTube video.

<div style="position: relative; width: 100%; aspect-ratio: 16 / 9; margin: 1.5rem 0; border-radius: 10px; overflow: hidden;">
  <iframe
    src="https://www.youtube-nocookie.com/embed/ybMshZii1RU"
    title="Softball on an Irish Island! | Wild Isle 2026 (Inis Oírr, Aran Islands)"
    style="position: absolute; inset: 0; width: 100%; height: 100%; border: 0;"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
    referrerpolicy="strict-origin-when-cross-origin"
    allowfullscreen
  ></iframe>
</div>

*(Prefer watching directly on YouTube? [Open Wild Isle 2026 on @lickylips](https://youtu.be/ybMshZii1RU).)*

## Starting With 22 GB of Scattered Footage

The raw media was split across two Google Drive folders and Google Photos: my own DJI drone clips and DSLR photos in one place, and shared phone videos from the rest of the squad in another.

Before downloading anything, I indexed the Drive folders first and deduplicated by filename. That skipped 202 duplicate files right away, plus 114 DSLR `.CR2` RAW files that already had matching `.JPG` versions (saving 2.7 GB without losing anything useful for a 1080p video).

That left 79 unique videos and 436 photos. Still way too much to watch end to end, so I didn't.

## Contact Sheets Instead of Scrubbing

Rather than opening clips one by one, I ran an indexing script over the folder using `ffprobe` and `ffmpeg`. It spat out a CSV with every clip's resolution, duration, and orientation, along with tiled contact sheets showing frame grabs from every video.

Scanning a handful of contact sheets takes five minutes. You can spot the keepers immediately (the turquoise harbour drone sweep, the ferry wake, the sunny swings at Páirc Peile, the Hawaiian shirts at night) and bin the shaky takeoffs, pocket shots, and blurry WhatsApp re-encodes without ever pressing play.

From there, the whole edit lived in a single `edit_timeline.json` file: 57 clips grouped into five short acts (cold open, ferry and island, Friday night team draw, Saturday games, sea swim and Saturday night, and the Sunday farewell) plus an intro sting and YouTube end screen.

## Automated Graphics and a Gentle Local Render

I'd recently put together a proper `lickylips` brand kit with four colour pillars, so Wild Isle went under the Community pillar (Signal Coral `#F43F5E`, `Space Grotesk` headings, and `JetBrains Mono` labels). A small Python script generated the intro card, lower-thirds, end screen, and 1280x720 thumbnail straight from those brand tokens.

Then `build_video.py` stitched all 57 clips together with crossfades and two Creative Commons tracks from Kevin MacLeod (*Wholesome* and *Carefree*), keeping the desktop usable by running FFmpeg with low CPU priority (`nice -n 15`) and idle disk I/O (`ionice -c 3`).

That gave me a clean `3:11` music cut (`Wild_Isle_2026_Music_Cut.mp4`). It looked great, except it still needed a voiceover to tie the weekend together.

## Cloning My Own Voice on a Colab L4 GPU

I wrote a tight 14-line timecoded script to fit the exact gaps between drone reveals and action shots. Then I did what I always do: put off sitting in a quiet room with a microphone for two weeks.

Since I'd been testing open-source, commercial-safe voice cloning models anyway, I decided to try cloning my own voice using a clean 17.8-second sample I'd recorded earlier. Running big TTS models on my local CPU VM was painfully slow, so I wired up a reusable Google Colab notebook on an NVIDIA L4 GPU.

I ran a quick A/B test on the L4 comparing two commercial-safe open-source models:

- **Qwen3-TTS 1.7B Base** (Apache-2.0): uses both the reference audio and its exact transcript.
- **Chatterbox** (MIT): faster generation, zero-shot from audio alone.

Both worked well, and Chatterbox was quicker, but **Qwen3-TTS 1.7B Base** was the clear winner for holding onto my actual Irish accent instead of drifting into a generic mid-Atlantic narrator voice. Happy with that.

## Teaching an AI Model Irish Place Names

Generating the Wild Isle narration as 14 separate timecoded lines worked nicely because I could drop each WAV onto its exact second on a `191.3`-second timeline. Every line landed right where the matching shot appeared, and if one line sounded off, I could delete that single file and re-roll it in twenty seconds.

The funniest snag was Irish spelling. Feed a TTS model *"Inis Oírr"*, *"Tigh Ruairí's"*, *"Páirc Peile"*, and *"craic"* raw and it'll confidently mangle every single one of them.

The fix was dead simple: feed the model phonetic spellings in the generation script, then swap them back to proper Irish spelling when generating the YouTube `.srt` subtitle file.

- `Inis Oírr` became `"Inish Ear"`
- `Tigh Ruairí's` became `"Tee Rory's"`
- `Páirc Peile Inis Oírr` became `"Park Pella Inish Ear"`
- `craic` became `"crack"`

Worked a treat. Every place name came out sounding natural, and the captions still look proper on screen.

## Mixing the Audio in 37 Seconds

Once `voiceover.wav` came back down from Google Drive, I made one classic mistake: I re-ran `build_video.py`, which missed a cache file on the joined master video and started slowly re-encoding all five acts on two CPU threads.

After realising what it was doing, I killed that job and ran a direct FFmpeg pass on the already-rendered `Wild_Isle_2026_Music_Cut.mp4` using `-c:v copy` (which leaves the video stream completely untouched and only mixes audio).

That pass added sidechain compression (`sidechaincompress`) so the background music ducks automatically whenever I'm talking and comes back up cleanly over the drone shots, then normalised the final mix to YouTube's `-14 LUFS` target. Total runtime: 37 seconds.

## Was It Worth Building the Pipeline?

For a single three-minute video, probably overkill. For actually getting videos finished and published instead of letting 22 GB of footage gather dust, it's been brilliant.

Everything I built here (the contact sheet indexer, JSON timelines, reusable Colab L4 voice cloning notebook, and fast `-c:v copy` audio remixing) is already paying off on the next upload. Give the Wild Isle video a watch above and let me know if you can tell where the voice clone had to learn Irish.
