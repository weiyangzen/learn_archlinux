# Research: sources/input/fcitx5/data/icon/128x128/apps/org.fcitx.Fcitx5.png

Source group: `group-022545-4f88cf18653f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/data/icon/128x128/apps/fcitx.png`
### Purpose
Legacy/alias app icon path for Fcitx5 in the 128x128 icon theme tree. This path exists as a symlink to the canonical desktop-ID-style icon filename.

### Important symbols/configuration
- Filesystem link: `fcitx.png -> org.fcitx.Fcitx5.png`
- Link mode: `lrwxrwxrwx`
- Resolved content hash matches canonical file (`sha256` identical), so no divergent pixel asset at this path.

### Dependencies
- Depends directly on sibling target file `org.fcitx.Fcitx5.png`.
- Depends on packaging/install process preserving symlinks (or otherwise duplicating target bytes).

### Integration role
- Supports icon lookup compatibility for consumers requesting `fcitx` icon name instead of `org.fcitx.Fcitx5`.
- Reduces duplication by reusing one canonical bitmap asset.

### Risks
- Symlink handling can break on tooling/platforms that flatten or drop links.
- If target file is renamed/moved without updating this link, icon resolution for `fcitx` name will fail.
- Tar/zip/release pipelines may unintentionally dereference or omit symlinks.

### Study notes
- `file` reports this as symbolic link.
- `sha256sum` on both paths is identical due to link resolution.
- Treat this as naming-compatibility glue, not an independent image source.

---

## FILE: `sources/input/fcitx5/data/icon/128x128/apps/org.fcitx.Fcitx5.png`
### Purpose
Canonical 128x128 RGBA application icon asset for Fcitx5 under desktop-ID naming convention.

### Important symbols/configuration
- PNG format: `128 x 128`, `8-bit/color RGBA`, non-interlaced.
- Size: `12896` bytes.
- Embedded metadata includes `tEXtSoftware=www.inkscape.org` (asset likely authored/exported via Inkscape).
- Serves as symlink target for `fcitx.png`.

### Dependencies
- No code-level dependencies; consumed by icon-theme/desktop launchers and packaging artifacts.
- Practical dependency on consistent icon naming conventions (`org.fcitx.Fcitx5`).

### Integration role
- Primary bitmap icon used when desktop entry/app ID resolves to `org.fcitx.Fcitx5`.
- Acts as single source of truth for at least two icon names via symlink aliasing.

### Risks
- Binary asset is opaque in source diff workflows; visual regressions are harder to review without image tooling.
- Inconsistent optimization/compression in future edits could bloat package size.
- Any change affects both canonical and alias paths simultaneously (via symlink), which is desirable but broad-impact.

### Study notes
- Given identical hash between this and `fcitx.png`, research and review should focus here for pixel/content changes.
- For future audits, use image diff tools (`compare`, `pngcheck`, or perceptual diff) rather than text/binary snippet inspection.

