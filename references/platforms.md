# Platform sticker specs

Checked against public platform documentation and skill references on
2026-12-18. Specs change; the platform console/documentation wins over
this table. Re-check before a store submission.

| Platform | Format | Size | Max file | Notes |
| --- | --- | --- | --- | --- |
| WhatsApp (animated) | WebP | exactly 512×512 | 500 KB | 3–30 stickers per pack, all animated or all static; tray icon 96×96 PNG; loop should return to first frame |
| WhatsApp (static) | WebP | exactly 512×512 | 100 KB | tray icon 96×96 PNG |
| Telegram (animated) | WebM (VP9) or TGS | 512×512 | 256 KB (WebM) | needs ffmpeg with libvpx-vp9 for WebM |
| LINE (animated) | APNG | up to 320×270 | 300 KB | sets of 8, 16 or 24; main + tab images required |
| Discord (emoji/sticker) | PNG/GIF/WebP | 320×320 sticker, 128×128 emoji | 512 KB | transparent background |
| Slack (emoji) | PNG/GIF | 128×128 | 128 KB | transparent background |
| Generic GIF | GIF | one canvas size per pack | keep under ~2 MB for chat | transparent corners, seamless loop, ~12 frames |

Rules that apply everywhere:

- Pad with transparency to reach the required canvas; never stretch the
  character.
- Keep one simple motion per sticker, readable at 160 px.
- First frame must read as the complete sticker on its own.
- Verify every file programmatically (format, dimensions, transparency,
  frames, bytes) before packaging.
