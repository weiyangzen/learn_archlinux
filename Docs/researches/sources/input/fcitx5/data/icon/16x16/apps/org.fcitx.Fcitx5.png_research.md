# Research: sources/input/fcitx5/data/icon/16x16/apps/org.fcitx.Fcitx5.png

Source group: `group-022546-971e99db8b0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/data/icon/16x16/apps/fcitx.png`

**Purpose**
Legacy app icon entry for Fcitx5 at 16x16 size, provided as a compatibility name.

**Important symbols/configuration**
- This is a **symbolic link**: `fcitx.png -> org.fcitx.Fcitx5.png`.
- Link mode is `777` (standard for symlinks on Linux; target permissions control access).

**Dependencies**
- Depends entirely on sibling target file `org.fcitx.Fcitx5.png`.
- Relies on filesystem/package tooling preserving symlinks correctly.

**Integration role**
- Supports icon lookup paths expecting historical name `fcitx`.
- Avoids duplicate binary payload while mapping old and new naming schemes.

**Risks**
- On platforms or archive flows that dereference/strip symlinks, this alias may break or duplicate unexpectedly.
- If target filename changes without updating symlink, icon resolution for `fcitx` name fails.

**Study notes**
- `sha256sum` on this path matches target (expected when dereferenced by tools).
- Treat as naming alias, not independent artwork source.

---

## FILE: `sources/input/fcitx5/data/icon/16x16/apps/org.fcitx.Fcitx5.png`

**Purpose**
Canonical 16x16 RGBA PNG icon asset for Fcitx5 app identifier `org.fcitx.Fcitx5`.

**Important symbols/configuration**
- Format: PNG, `16x16`, `8-bit/color RGBA`, non-interlaced.
- File size: `783` bytes.
- Embedded text chunk indicates Inkscape export origin (`Software: www.inkscape.org`).

**Dependencies**
- Consumed by desktop/icon-theme resolution flows (e.g., app ID-based icon lookup).
- Serves as symlink target for `fcitx.png`.

**Integration role**
- Acts as single source of truth for this size bucket in app icon set.
- Provides canonical modern app-id naming while allowing legacy alias via symlink.

**Risks**
- Very small raster size can look blurry on fractional scaling if larger fallback/mipmap selection fails.
- If packaging excludes this file, both canonical and alias names break at once.

**Study notes**
- Binary hash: `d1d32581abcf1cc658c706104bd1b67991c371304c212e6f94da2fca4e0ea4ea`.
- Given alias design, updates should be made here only; symlink should remain stable unless naming policy changes.

