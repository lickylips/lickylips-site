---
title: "Building a Music Bingo Generator: From Desktop and Mobile Plans to a Simple Web App"
description: "How a tool for turning pub playlists into printable 2-up A4 music bingo cards started as a desktop and mobile app idea, hit the realities of app stores and YouTube scraping, and settled into a self-hosted web app."
pubDate: 2026-12-15
pillar: community
tags:
  - "python"
  - "streamlit"
  - "homelab"
  - "community"
  - "bingo"
---

Running a music bingo night for a pub or club fundraiser is great craic, right up until you're the one stuck making 30 unique bingo cards the night before.

Doing it by hand in Word or Excel takes ages. You either end up with tiny text nobody can read in a dim pub, or two people shouting "Bingo!" on the exact same card because you forgot to shuffle a row.

So I built **[Music Bingo Generator](https://musicbingo.lickylips.me)**. You feed it a playlist (a YouTube Music link, an `.m3u` file, or a Windows Media Player `.wpl` file) and it spits out clean, printable 2-up A4 PDF cards ready for the printer.

What I learned most from this project wasn't the PDF code. It was how the shape of the app changed as I went, and why a browser-based app turned out to be by far the easiest way forward.

---

## How the Idea Evolved (Desktop, Mobile, and the Browser)

When I started sketching this out, I didn't picture a web app at all. I went through three different versions of how it should be built, and each one taught me a quick lesson in pros and cons.

### 1. The Windows Desktop Idea
At first, a Windows desktop app seemed like the obvious choice. Most local hosts and DJs run their music nights off a Windows laptop, often with folders of MP3s and Windows Media Player `.wpl` playlists.

* **The pros:** Direct access to local files, works offline, and feels familiar on a laptop.
* **The cons:** The moment you want to share it with a friend, you're packaging `.exe` installers, explaining Windows security popups, and emailing out a fresh installer every time you fix a layout bug. Grand if it's only ever for your own machine, a pain for anyone else.

### 2. The Native Android App (React Native & Expo)
Next, I actually built a proper Android app using React Native and Expo. It generated the PDFs right on the phone and handed them straight to the native share sheet so you could send them to WhatsApp or a printer. I even pushed it all the way to Google Play Internal Testing.

* **The pros:** Handy to have on your phone, clean native sharing, and no browser chrome getting in the way.
* **The cons:** The friction piled up fast. Scraping YouTube Music directly from a phone kept hitting consent walls and bot blocks, so I had to spin up a separate Node.js proxy on Vercel using the official YouTube Data API just to fetch a playlist. On top of that came all the Google Play ceremony: package ID mismatches, upload signing keys, build quirks, and waiting on a fresh store build just to tweak a font size or app title.

### 3. Settling on a Self-Hosted Web App
While I was wrestling with mobile builds, I already had a Python and Streamlit prototype doing the heavy lifting. Moving that into a Docker container on my TrueNAS server (routed through a Cloudflare Tunnel to `musicbingo.lickylips.me`) turned out to be the simplest answer by a mile.

It's the same lesson I landed on when building [Bingo Jar Organizer](/blog/bingo-jar-organizer/) as a Progressive Web App (PWA). Putting the tool in the browser cuts out almost all the distribution headaches:

* **No installs, no app stores:** Open the link on a Windows laptop or a phone and you're straight in.
* **Simpler YouTube Music imports:** Running Python (`ytmusicapi`) on the server reads public YouTube Music playlists directly, without needing that separate Vercel proxy.
* **Instant updates:** The app folder is bind-mounted straight into the TrueNAS container, so fixing a bug or adding a feature before a fundraiser takes seconds instead of a whole build-and-submit cycle.

If I were starting a small community tool from scratch tomorrow, I'd skip native desktop and mobile altogether and go straight to a web app or PWA.

![Music Bingo Generator web app showing the configuration sidebar and loaded track preview](/images/posts/music-bingo-generator-1.png)

---

## Under the Hood: From Playlist to 2-Up A4 PDF

Once the hosting side was out of the way, the fun part was making the printed sheets actually nice to use in a noisy, dimly lit pub.

* **Three playlist formats:** You can paste a public YouTube Music URL, upload a standard `.m3u` / `.m3u8` playlist, or drop in a Windows Media Player `.wpl` file (which is just XML under the hood, added after a local host sent me over 20 of them to convert).
* **Cleaning up messy song titles:** Streaming services and MP3 tags love tacking on clutter like `(2009 Remaster)`, `[Official Video]`, or `(Original Mix)`. A small regex strips those tags out before they ever hit a bingo square so the cards stay clean.
* **2-up A4 layout with ReportLab:** Printing one card per page burns through paper fast. Using Python's `ReportLab` library, the app packs two cards vertically onto a single A4 sheet with a thick border, a custom header (like `80s Classics - Round 1`), and an optional toggle to show or hide the artist name underneath each track.
* **Dynamic font sizing:** Song titles vary wildly in length (*"Jump"* vs *"It's the End of the World as We Know It"*). The renderer checks the character count of each title and steps the font size down automatically (from `14pt` down to `8pt` on a 5x5 grid) so long tracks wrap neatly inside the box instead of spilling over the edges.

![Sample 2-up A4 Music Bingo PDF cards generated with ReportLab and dynamic font sizing](/images/posts/music-bingo-generator-2.png)

---

## Features That Came from Real Nights

Just like with Bingo Jar, the most useful additions didn't come from the original design doc. They came from actually printing sheets for real nights:

* **Alphabetical Master Host Tracklist (Page 1):** When someone shouts "Bingo!" across a loud room, the host needs to check their card fast. The PDF now includes an optional Page 1 master tracklist sorted alphabetically with `[ ]` tick boxes so the host can mark off played songs and verify a winner in ten seconds.
* **3x3 Speed Rounds & Jackpot Mode:** Ahead of a Dodgeball Club fundraiser night at the local bar, we wanted quicker warm-up rounds alongside the full 5x5 game. Adding a 3x3 grid option (with larger `16pt` text) and a **Jackpot Mode** toggle (dropping the centre `FREE SPACE` so every square counts) only took a few minutes and was live straight away.

![Alphabetical master host tracklist generated as Page 1 of the PDF with checkboxes](/images/posts/music-bingo-generator-3.png)

---

## A Few Snags Along the Way

Nothing ever goes completely smoothly on the first run:

1. **Custom CSS breaking Streamlit's icons:** When I gave the app a dark purple-and-magenta theme with custom Google Fonts, a broad CSS font selector accidentally overrode Streamlit's built-in Material Icons. File uploaders and buttons turned into garbled text like `uploadpload` until I narrowed the CSS down to specific text tags and set the dark theme colours properly in `.streamlit/config.toml`.
2. **The accidental `venv/` commit:** Classic early mistake. My very first git push accidentally included the entire Python virtual environment (860 files). A quick `.gitignore` cleanup sorted it, though it's a good reminder to add `.gitignore` before running `git add .`.
3. **TrueNAS port mismatch:** When I first moved the app off Streamlit Community Cloud onto TrueNAS, I mapped host port `9501` to container port `9501` while Streamlit was quietly listening on `8501`. Five minutes of staring at a blank page before spotting that one.

---

## Give It a Whirl

**[Music Bingo Generator is live at musicbingo.lickylips.me](https://musicbingo.lickylips.me)** and free for anyone to use. Paste in a public YouTube Music playlist or upload an `.m3u` / `.wpl` file, pick your grid size, and download a ready-to-print PDF.

If you run a pub night, club fundraiser, or party and give it a go, let me know in the comments how you get on.
