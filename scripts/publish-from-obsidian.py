#!/usr/bin/env python3
"""
Obsidian -> Astro publisher for lickylips.me

Scans Obsidian's `02 Areas/Personal Website/Posts & Projects/` folder for notes
with `publish: true` in their YAML frontmatter, converts Obsidian syntax
(embeds, wikilinks, callouts) into clean Astro Markdown, optimises embedded
images into `public/images/posts/`, and optionally commits & pushes to GitHub
(triggering automatic Cloudflare Pages deployment).

Usage:
  python3 scripts/publish-from-obsidian.py             # publish + git commit & push
  python3 scripts/publish-from-obsidian.py --dry-run   # preview without writing
  python3 scripts/publish-from-obsidian.py --no-push   # write files locally only
"""

import argparse
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

VAULT_ROOT = Path("/nfs/hybrid_home/Documents/Obsidian Vault")
POSTS_SRC_DIR = VAULT_ROOT / "02 Areas" / "Personal Website" / "Posts & Projects"
ATTACHMENTS_DIRS = [
    VAULT_ROOT / "Attachments",
    POSTS_SRC_DIR,
    VAULT_ROOT,
]

SITE_ROOT = Path(__file__).resolve().parent.parent
BLOG_DEST_DIR = SITE_ROOT / "src" / "content" / "blog"
IMG_DEST_DIR = SITE_ROOT / "public" / "images" / "posts"

VALID_PILLARS = {"homelab", "retro", "flight", "community"}
INTERNAL_TAGS = {"draft", "published", "publish", "wip", "blog", "website"}

try:
    from PIL import Image, ImageOps
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


def slugify(text: str) -> str:
    s = text.lower().strip()
    s = re.sub(r"['’]", "", s)
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def parse_frontmatter(raw: str):
    """Lightweight YAML frontmatter parser (no external dependencies required)."""
    if not raw.startswith("---\n"):
        return {}, raw
    end = raw.find("\n---\n", 4)
    if end == -1:
        return {}, raw
    fm_block = raw[4:end]
    body = raw[end + 5 :].lstrip("\n")

    meta = {}
    current_list_key = None
    for line in fm_block.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        list_match = re.match(r"^\s*-\s+(.*)$", line)
        if list_match and current_list_key:
            val = list_match.group(1).strip().strip('"').strip("'")
            meta[current_list_key].append(val)
            continue
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            if val == "":
                meta[key] = []
                current_list_key = key
            else:
                current_list_key = None
                if val.startswith("[") and val.endswith("]"):
                    items = [x.strip().strip('"').strip("'") for x in val[1:-1].split(",") if x.strip()]
                    meta[key] = items
                elif val.lower() in ("true", "false"):
                    meta[key] = val.lower() == "true"
                else:
                    meta[key] = val.strip('"').strip("'")
    return meta, body


def find_attachment(filename: str, note_dir: Path) -> Path | None:
    candidates = [note_dir / filename]
    for d in ATTACHMENTS_DIRS:
        candidates.append(d / filename)
    for c in candidates:
        if c.is_file():
            return c
    # Fallback recursive search inside Attachments
    att = VAULT_ROOT / "Attachments"
    if att.is_dir():
        for match in att.rglob(Path(filename).name):
            if match.is_file():
                return match
    return None


def copy_and_optimise_image(src: Path, dest: Path, dry_run: bool) -> None:
    if dry_run:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    ext = src.suffix.lower()
    if HAS_PIL and ext in (".jpg", ".jpeg", ".png", ".webp"):
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if ext in (".jpg", ".jpeg") and im.mode != "RGB":
                im = im.convert("RGB")
            im.thumbnail((1600, 1600))
            if ext in (".jpg", ".jpeg"):
                im.save(dest, "JPEG", quality=85, optimize=True)
            else:
                im.save(dest, optimize=True)
    else:
        shutil.copy2(src, dest)


def convert_obsidian_markdown(body: str, slug: str, note_dir: Path, dry_run: bool):
    """Convert Obsidian embeds, wikilinks, and callouts into clean Astro Markdown."""
    img_counter = 0
    copied_images = []

    # 1. Embedded images: ![[image.png]] or ![[image.png|Alt text]]
    def replace_embed(match):
        nonlocal img_counter
        inner = match.group(1).strip()
        parts = inner.split("|", 1)
        target = parts[0].strip()
        alt = parts[1].strip() if len(parts) > 1 else Path(target).stem.replace("-", " ").replace("_", " ")
        # Ignore numeric-only Obsidian width aliases like ![[img.png|400]]
        if alt.isdigit():
            alt = Path(target).stem.replace("-", " ").replace("_", " ")

        src = find_attachment(target, note_dir)
        if not src:
            print(f"  WARN: embedded asset not found: {target}")
            return match.group(0)

        img_counter += 1
        ext = src.suffix.lower() or ".png"
        dest_name = f"{slug}-{img_counter}{ext}"
        dest_path = IMG_DEST_DIR / dest_name
        copy_and_optimise_image(src, dest_path, dry_run)
        copied_images.append(dest_name)
        return f"![{alt}](/images/posts/{dest_name})"

    body = re.sub(r"!\[\[([^\]]+)\]\]", replace_embed, body)

    # 2. Wikilinks: [[Path/Note|Display]] -> Display, [[Path/Note]] -> Note
    def replace_wikilink(match):
        inner = match.group(1).strip()
        if "|" in inner:
            return inner.split("|", 1)[1].strip()
        return inner.split("/")[-1].strip()

    body = re.sub(r"\[\[([^\]]+)\]\]", replace_wikilink, body)

    # 3. Obsidian callouts: > [!tip] Title -> > **Title**
    def replace_callout(match):
        kind = match.group(1).capitalize()
        title = (match.group(2) or "").strip() or kind
        return f"> **{title}**"

    body = re.sub(r"^>\s*\[!([A-Za-z0-9_-]+)\][+-]?\s*(.*)$", replace_callout, body, flags=re.MULTILINE)

    return body, copied_images


def extract_title_and_body(meta: dict, body: str, fallback_stem: str):
    title = meta.get("title")
    lines = body.splitlines()
    if lines and lines[0].startswith("# "):
        h1 = lines[0][2:].strip()
        if not title:
            title = h1
        # Strip duplicate leading H1 since Astro renders title from frontmatter
        body = "\n".join(lines[1:]).lstrip("\n")
    return title or fallback_stem, body


def make_excerpt(body: str) -> str:
    for para in body.split("\n\n"):
        cleaned = para.strip()
        if not cleaned or cleaned.startswith("#") or cleaned.startswith(">") or cleaned.startswith("!["):
            continue
        cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
        cleaned = re.sub(r"[*_`]", "", cleaned)
        cleaned = re.sub(r"\s+", " ", cleaned).strip()
        if len(cleaned) > 160:
            cleaned = cleaned[:157].rstrip() + "..."
        return cleaned
    return ""


def yaml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def publish_note(note_path: Path, dry_run: bool) -> str | None:
    raw = note_path.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)
    if meta.get("publish") is not True:
        return None

    title, body = extract_title_and_body(meta, body, note_path.stem)
    slug = str(meta.get("slug") or slugify(note_path.stem))
    pub_date = str(meta.get("pubDate") or meta.get("created") or datetime.date.today().isoformat())[:10]
    pillar = str(meta.get("pillar") or "homelab").lower()
    if pillar not in VALID_PILLARS:
        pillar = "homelab"

    raw_tags = meta.get("tags") if isinstance(meta.get("tags"), list) else []
    tags = [t for t in raw_tags if t.lower() not in INTERNAL_TAGS]

    body, copied_images = convert_obsidian_markdown(body, slug, note_path.parent, dry_run)
    description = str(meta.get("description") or make_excerpt(body))

    tags_yaml = ""
    if tags:
        tags_yaml = "tags:\n" + "\n".join(f'  - "{yaml_escape(t)}"' for t in tags) + "\n"

    out_md = (
        "---\n"
        f'title: "{yaml_escape(title)}"\n'
        f'description: "{yaml_escape(description)}"\n'
        f"pubDate: {pub_date}\n"
        f"pillar: {pillar}\n"
        f"{tags_yaml}"
        "---\n\n"
        f"{body.rstrip()}\n"
    )

    dest_file = BLOG_DEST_DIR / f"{slug}.md"
    action = "[DRY-RUN] Would write" if dry_run else "Wrote"
    print(f"{action} {dest_file.relative_to(SITE_ROOT)} [{pillar}, {pub_date}, {len(copied_images)} imgs]")
    if not dry_run:
        BLOG_DEST_DIR.mkdir(parents=True, exist_ok=True)
        dest_file.write_text(out_md, encoding="utf-8")
    return slug


def main():
    parser = argparse.ArgumentParser(description="Publish Obsidian notes with publish: true to Astro")
    parser.add_argument("--dry-run", action="store_true", help="Preview without modifying files or pushing")
    parser.add_argument("--no-push", action="store_true", help="Write files locally without git commit/push")
    args = parser.parse_args()

    if not POSTS_SRC_DIR.is_dir():
        print(f"ERROR: Obsidian posts folder not found: {POSTS_SRC_DIR}", file=sys.stderr)
        sys.exit(1)

    published_slugs = []
    for note in sorted(POSTS_SRC_DIR.glob("*.md")):
        slug = publish_note(note, args.dry_run)
        if slug:
            published_slugs.append(slug)

    if not published_slugs:
        print("No notes with `publish: true` found in Posts & Projects/.")
        print("Add `publish: true` to a note's YAML frontmatter in Obsidian to publish it.")
        return

    if args.dry_run or args.no_push:
        return

    # Stage, commit, and push if there are actual changes
    subprocess.run(["git", "add", "src/content/blog", "public/images/posts"], cwd=SITE_ROOT, check=True)
    diff = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=SITE_ROOT)
    if diff.returncode == 0:
        print("No content changes to commit (already up to date).")
        return

    msg = f"Publish from Obsidian: {', '.join(published_slugs)}"
    subprocess.run(["git", "commit", "-m", msg], cwd=SITE_ROOT, check=True)
    subprocess.run(["git", "push", "origin", "main"], cwd=SITE_ROOT, check=True)
    print("Pushed to GitHub — GitHub Actions will deploy to https://lickylips.me shortly.")


if __name__ == "__main__":
    main()
