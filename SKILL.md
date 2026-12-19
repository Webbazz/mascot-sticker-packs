---
name: mascot-sticker-packs
description: Turn a mascot or character reference into a consistent set of pose variants delivered as transparent PNGs, looping GIFs and platform-ready animated stickers (WhatsApp, Telegram, LINE, Discord, Slack), with a character lock, manifest plan, motion presets and programmatic validation. No paid APIs. Use whenever the user asks for character variants, cutouts, GIFs or stickers.
---

# Mascot sticker packs

Turn a mascot or character reference the user owns into a consistent set of
pose variants delivered as transparent PNGs, looping GIFs and platform-ready
animated stickers. Use it whenever the user asks for character variants,
cutouts, GIFs or stickers.

**No paid APIs.** Generate with the image tool already available in the
session and do cutout, animation, validation and packaging locally with
Python 3 + Pillow and ffmpeg. Never require an external API key, credits or a
paid service for this workflow; if a step would need one, say so and offer
the local route instead.

Pipeline: **plan (manifest) → character lock → generate → cut out → animate
→ validate → visual QA → fix only what failed → package → deliver.**

## 1. Plan first: manifest

- Before generating, write a `manifest.json` for the pack (template in
  `assets/manifest-template.json`): one entry per variant with a stable
  slug, pose, expression, prop/outfit change, caption (exact copy, see
  below), motion preset, target platforms and output filenames.
- Count the variants the user asked for and finish the full set. Name files
  by slug (`01-festejando.png`, `01-festejando.gif`, …) so a missing or
  duplicated pose is easy to spot.
- The manifest is the resume point: if a generation stalls or a variant
  fails QA, keep every accepted file and redo only the failed entry. Never
  regenerate the whole pack to fix one sticker.
- When the user has no pose list, offer the standard educational set first
  and let them swap poses: neutral, welcome, tip, thinking, encouraging,
  warning, celebration — plus any subject-specific poses they ask for.

## 2. Character lock (character bible)

- Start from the reference image the user supplied and write a short
  character bible before generating (template in
  `references/character-bible-template.md`): name, species/form,
  proportions, colors, clothing, exact logo/text on clothing, expression
  style, distinctive anatomy, and what must never change.
- Repeat that lock paragraph verbatim in every generation prompt, together
  with the reference image. Change only the pose, prop or outfit named in
  the manifest entry; keep everything else unchanged.
- Iterate one dimension at a time when refining a pose (pose, then prop,
  then caption), so a fix does not drift the character.
- Text on clothing is text-critical: quote it exactly in the prompt
  (for example `Mate+`, with its colors) and check it letter by letter in
  QA. A misspelled logo is a failed variant, not a detail.

## 3. Generate

- Generate text-critical variants one at a time, not as a grid/atlas: a
  single image per call keeps identity and exact text under control and
  isolates failures to one scene. Use a sheet/atlas only when the user
  wants many quick expressions and accepts more drift and cutting risk,
  and say that trade-off plainly.
- Generate each variant on a plain solid green background with no shadows
  when the result will be cut out, so the background removes cleanly.
  Warn before generating if a prop or outfit is green or near-green, since
  chroma removal can eat it; pick a different background color then.
- Keep one canvas size and framing across the whole set so variants sit
  consistently side by side in a catalog.

## 4. Captions

- Keep captions short (one to three words), quote the exact copy in the
  manifest and in the prompt, and never mix languages inside one pack
  unless the user asks for it.
- Prefer adding captions locally (Pillow) over asking the image model to
  draw them when exact spelling matters; local text is deterministic and
  can be animated (pop, typewriter, wave, shake, static).
- A wrong caption fails only that variant: fix or regenerate that entry,
  keep the rest.

## 5. Cut out

- Remove the green background and save a transparent PNG for every variant,
  even when the user only asked for GIFs or stickers, so a still version
  exists for reuse across GIFs, stickers, print and video covers.
- Inspect a preview of each cutout before delivering it, paying attention
  to green or near-green details on props and clothing, halos on edges,
  and cropped limbs, hats or props.

## 6. Animate: motion presets

Build the looping animation from the transparent still (about 12 frames,
seamless loop, last frame returning to the first). Pick the preset in the
manifest; one simple motion per sticker, readable at small size:

| Preset | Motion | Good for |
| --- | --- | --- |
| bounce | gentle vertical bounce + slight scale | celebrating, greeting |
| sway | small rotation side to side | thinking, tip |
| wave | horizontal sway with tilt | hello, pointing |
| jump | bigger vertical hop, squash on landing | celebration |
| shake | fast small horizontal shake | no, warning, confused |
| nod | small vertical dip, slower | yes, encouraging |
| zoom | scale pulse toward viewer | surprise, inspector, emphasis |
| slide | horizontal travel and return | pointing forward, presenting |

- Tell the user plainly that the motion is a looped preset made from a
  still image when that is what you made, rather than full limb/keyframe
  animation. Offer real keyframe or video animation only as a separate,
  explicitly chosen step.

## 7. Validate programmatically

- Run `scripts/validate_pack.py` on the output folder before saying the
  pack is ready. It checks, per file: format, dimensions, transparency in
  the corners for PNG/WebP, frame count for GIF/WebP, and file size
  against the target platform limit.
- Platform specs (size, format, size limit, tray icon, pack count) live in
  `references/platforms.md` with their check date. The platform console
  wins over that table; re-check official docs when a spec decides
  acceptance.
- WhatsApp animated stickers: exactly 512×512 WebP, under 500 KB each,
  padding with transparency to reach the square instead of stretching the
  character, 96×96 PNG tray icon, and a short install note explaining
  adding the WebP files through a sticker maker app.
- Trim frames, colors or quality to meet a size limit; never shrink the
  character inside the canvas to save bytes without saying so.

## 8. Visual QA checklist

Scripts cover deterministic checks; also look at every variant and fail it
if any of these appear, then redo only that entry:

- character drift (face, proportions, colors, clothing changed)
- wrong or misspelled text/logo, wrong caption
- repeated pose already in the pack
- malformed hands/paws, extra limbs
- cropped borders (hat, prop or limb touching the edge unintentionally)
- damaged subject colors or green spill after cutout

## 9. Package and deliver

- Deliver a numbered catalog or contact sheet as a JPG so the user can
  pick a pose at a glance, since JPG previews load more reliably in chat
  than WebP embeds.
- Bundle the full set in one ZIP (transparent PNGs, GIFs, platform
  stickers, tray icon, install note, manifest) and attach both the JPG
  preview and the ZIP in the same message. State counts that match the
  files actually in the ZIP.
- Offer once to keep the catalog and ZIP updated as new variants are
  created, and treat no reply as neither approval nor rejection rather
  than asking again.
- Reuse transparent PNGs from an earlier set as the source for a new
  format instead of regenerating the character, so poses stay identical
  across GIFs, stickers and print.
- Extract the final frame of a character video as a JPG cover when the
  user will share the video, and check its duration, aspect ratio and
  file size against the destination, such as a WhatsApp status or a reel.

## Rights and provenance

- Only make packs from characters the user owns or has rights to use.
  Say plainly that platform approval (for example a sticker store review)
  is decided by the platform and is not promised.
- Keep the character bible, manifest and prompt lock with the pack as
  versioned files, so the set can be extended later without re-deriving
  the character from memory.

## Available connectors

- Use `muse.connector_search` to find other connectors and
  `muse.skill_search` to find related skills.

## Alternatives for better results

- Build one complete pose first and let the user react to identity, style
  and motion before generating the full set, when the character or style
  is new.
- Offer a printable or downloadable sheet of the same poses when learners
  will use them away from chat, keeping pose names identical across
  versions.
