---
title: "Building a 16-Bit Personal Theme (and Launch Videos) for My K36 Handheld"
description: "How I turned personal photos into 16-bit pixel art, built a 640x480 EmulationStation formatVersion 4 theme with custom console graphics and randomized launch videos, and packaged it to install on any 4:3 ES handheld."
pubDate: 2026-12-10
pillar: retro
tags:
  - "retro-gaming"
  - "handhelds"
  - "k36"
  - "arkos"
  - "emulationstation"
  - "pixel-art"
---

A couple of weeks ago I brought a dead **K36 handheld** back to life with a fresh MicroSD card, **ArkOS4Clone**, and a curated Top-50 library synced from my TrueNAS RomM server. At the time I threw together an ArkOS-native port of TechDweeb's orange theme just to get a clean 4:3 layout working.

It looked grand, but after refreshing my personal **lickylips** brand kit (Carbon Slate, Bench Amber, Workshop Teal, and the chamfered `LL` badge), I wanted the K36 to feel properly mine. Not just a colour swap, either. I wanted something fun every time I booted it up or launched a game.

So over a couple of late-night tinkering sessions, I built **lickylips-pixelworlds**: a full `640x480` EmulationStation (`formatVersion 4`) theme with 22 custom 16-bit console graphics, 16-bit pixel-art versions of myself holding controllers, a matching All-Stars boot splash, and 7 short 16-bit game launch videos.

![16-Bit All-Stars K36 boot splash screen with the chamfered LL badge and 7 pixel-art alter-egos](/images/posts/k36-theme-splash-allstars.png)

---

## Starting with the 16-Bit Launch Videos

The whole theme actually grew out of a side quest. I wondered if I could take real photos from my camera roll and turn them into short 3-second 16-bit arcade clips to play randomly whenever a game launches on the K36.

Instead of trying to generate blurry AI video directly, we went the proper retro route:

1. Generate a consistent 4-frame 16-bit pixel-art sprite sheet from a photo on a flat magenta (`#FF00FF`) background.
2. Generate a matching 16-bit SNES/Genesis background scene.
3. Composite the sprites at native `320x240` pixel art in Python (`Pillow` + `numpy`), add hit-stop flashes, screen shake, particle trails, and scanlines, then scale 2x nearest-neighbour up to a crisp `640x480`.
4. Synthesise matching 16-bit chiptune sound effects (square waves, triangle waves, and stepped retro noise) and encode a tiny H.264 MP4 with FFmpeg.

First up was a **Navan Dragons softball** swing. It took four revisions to nail, and honestly the snags were half the craic. In `v01`, the batter was facing away from the diamond. In `v02`, slicing the sprite sheet down the middle left the tip of his bat floating in the dugout on the follow-through frame. In `v03`, his cleats were standing too far in front of home plate. By `v04`, with connected-component sprite extraction and exact home-plate alignment, it finally clicked.

![16-bit Navan Dragons softball game launch animation at 640x480](/images/posts/k36-theme-launch-softball.gif)

Once the pipeline was humming, I couldn't stop at one. I ended up building a pool of **7 randomized 16-bit launch clips**:

* **Softball:** Navan Dragons batter crushing a pitch side-on at home plate.
* **Dodgeball:** Meath Dodgeball `#53` charging up a *Super Dodge Ball* fireball shot across a wooden gym court.
* **Dance Dance Revolution:** Two-player neon arcade stage with scrolling pixel arrows and a 150 BPM Eurobeat chiptune beat.
* **Snowboarding:** Carving up an alpine kicker ramp into a big-air Indy grab.
* **NYC Platformer:** Sprinting out of a Manhattan subway entrance, bonking a `?` block for a pixel pepperoni slice (`+1UP!`), and vaulting a yellow cab.
* **Championship Boxing:** A *Super Punch-Out!!* style ring where a rival boxer gets launched off his feet and laid out flat with orbiting dizzy stars.
* **Campfire at Night:** A cosy *Chrono Trigger* style forest clearing with crackling flames, drifting embers, and a pint (`HP RESTORED!`).

On the boxing clip, I caught both fighters standing in front of the foreground ropes on the first pass. Pulling the 3 horizontal red and cream ring ropes out of the background as a separate foreground mask and layering them back on top of the fighters sorted the depth immediately.

![16-bit championship boxing knockout launch animation with foreground ring-rope layering](/images/posts/k36-theme-launch-boxing.gif)

---

## Turning Those 7 Worlds Into an EmulationStation Theme

Looking at the finished clips, it felt like a waste to leave those 16-bit worlds hidden behind a plain dark menu. So we exported all 7 pixel-art backdrops and character cutouts and built the theme around them.

The first version (`v2`) had a big riveted Workshop Steel text box on the left with a paragraph describing each console. Once I saw it on the K36's 3.5-inch screen, though, I realised I didn't want to read a paragraph on the system picker. I wanted to see **the actual game console** I was about to play, with my 16-bit character holding a controller beside it.

For `v3`, we shrunk the left text card down to a compact top-left badge (era pill, console name, and live game count), generated 22 crisp isometric 16-bit console graphics on glowing pedestals, and made 8 controller-holding versions of my 16-bit character to match each world.

![Super Nintendo system view with 16-bit SNES graphic and Softball hero holding a SNES controller](/images/posts/k36-theme-snes-v3.png)

![Sega Dreamcast system view with 16-bit Dreamcast graphic over the Alpine Snowboarding world](/images/posts/k36-theme-dreamcast-v3.png)

![PlayStation One system view with 16-bit PS1 graphic inside the Championship Boxing ring](/images/posts/k36-theme-psx-v3.png)

![Nintendo 64 system view with 16-bit N64 graphic over the Manhattan platformer street](/images/posts/k36-theme-n64-v3.png)

There was one last classic pixel-extraction snag on the Sega hardware sheet: my first border-stripper accidentally sliced the bottom half off the Dreamcast, turning it into a white triangle. Switching Sega to exact cell-interior cropping fixed all 6 Sega consoles in one go.

Inside the gamelist view, the pixel world dims down behind a translucent Carbon Slate list on the left and a riveted frame for RomM box art on the right, with the matching controller-holding mascot perched in the corner of the description box.

![Game Boy gamelist view over the dimmed starry campfire world with perched pixel mascot](/images/posts/k36-theme-gamelist-gb.png)

---

## Why Pre-Baked `640x480` Layers Work So Well on ArkOS

If you've ever tried dropping a modern Batocera theme onto **ArkOS** or **ArkOS4Clone**, you'll know the pain: ArkOS runs EmulationStation `formatVersion 4`, which ignores Batocera `ifSubset` blocks and prints raw `{system:name}` strings straight onto the screen.

To keep `lickylips-pixelworlds` fast and rock-solid on an RK3326 handheld:

* **Pure `formatVersion 4` XML:** Zero Batocera tokens, zero external dependencies, and bundled TrueType fonts (`Go-Bold`, `Go-Regular`, `Go-Mono-Bold`).
* **Pre-baked `640x480` PNG art layers:** Each console gets its own `art/system/<sys>.png` and `art/gamelist/<sys>.png`, and each `<sys>/theme.xml` simply includes the master `theme.xml` and swaps those two image paths.
* **Neutral `default.png` fallback:** After auditing my SD card and adding 8 extra populated systems (`dreamcast`, `n64`, `nds`, `pico-8`/`pico8`, `psp`, `pspminis`, `psx`, `segacd`), I replaced the default fallback with a generic **Retro Library** campfire screen so any future console never pretends to be SNES.
* **30 systems covered:** All 22 populated consoles, `pico8` alias, 6 standard ArkOS collections/menus, and the neutral fallback, all validated with zero XML errors.

---

## Download & Install on Your Own EmulationStation Handheld

If you want to give it a whirl on your own `640x480` (4:3) ArkOS, ArkOS4Clone, AmberELEC, or RetroPie setup (or crack it open and swap in your own pixel-art sprites), you can grab the packaged theme right here:

**[Download `es-theme-lickylips-pixelworlds-v1.0.zip` (~7.5 MB)](/downloads/es-theme-lickylips-pixelworlds-v1.0.zip)**

### Quick Install (ArkOS / K36 / R36S)
1. Unzip `es-theme-lickylips-pixelworlds-v1.0.zip`.
2. Copy the `lickylips-pixelworlds` folder into `EASYROMS/themes/` (or `/roms/themes/`).
3. Boot your handheld and go to **START -> UI Settings -> Theme Set -> `lickylips-pixelworlds`**.
4. *(Optional)* Inside `lickylips-pixelworlds/bonus/` there's a `640x480` `logo.bmp` boot splash if you want to drop it onto your `BOOT` partition (back up your original `logo.bmp` first).

### Quick Install (RetroPie / Other `formatVersion 4` ES Builds)
1. Copy the `lickylips-pixelworlds` folder into `~/.emulationstation/themes/` (or `/etc/emulationstation/themes/`).
2. Restart EmulationStation and pick **`lickylips-pixelworlds`** from **UI Settings -> Theme Set**.

Overall I'm really happy with how this turned out. It's a bit silly, completely personal, and every time I scroll through consoles on the K36 it puts a grin on my face.
