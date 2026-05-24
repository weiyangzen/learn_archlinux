# Research: sources/input/fcitx5/data/icon/22x22/apps/org.fcitx.Fcitx5.png

Source group: `group-022547-bf9256c2aece`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/data/icon/22x22/apps/fcitx.png`
- **Purpose**: Legacy/short app icon name entry for `fcitx` at 22x22 size.
- **Important symbols/config**: This is a **symbolic link** to `org.fcitx.Fcitx5.png` (not a standalone bitmap).
- **Dependencies**: Depends entirely on target file existence and symlink preservation.
- **Integration role**: Provides name compatibility so icon lookup works for both `fcitx` and reverse-DNS naming.
- **Risks**:
  - Packaging/copy steps that dereference or drop symlinks can break alias behavior.
  - If target filename changes, this link becomes dangling.
- **Study notes**:
  - `ls -l` confirms `fcitx.png -> org.fcitx.Fcitx5.png`.
  - `sha256sum` matches target because content resolves through symlink.

### FILE: `sources/input/fcitx5/data/icon/22x22/apps/org.fcitx.Fcitx5.png`
- **Purpose**: Canonical 22x22 application icon asset for Fcitx5.
- **Important symbols/config**:
  - PNG signature valid.
  - `IHDR`: width `22`, height `22`, bit depth `8`, color type `6` (RGBA), non-interlaced.
  - `sBIT`: `08 08 08 08`.
  - `pHYs`: `609 x 609`, unit=1 (pixels per meter).
  - `tEXt Software`: `www.inkscape.org` (authoring/provenance hint).
- **Dependencies**: No runtime code deps; consumed by icon-theme/desktop icon loaders.
- **Integration role**: Primary bitmap backing both `org.fcitx.Fcitx5` and `fcitx` icon names (via symlink alias).
- **Risks**:
  - Very small fixed raster size (22x22) may look soft if scaled.
  - Single-source aliasing means accidental overwrite affects both names.
- **Study notes**:
  - File type: PNG RGBA, size `1174` bytes.
  - Hash: `92f490eace20e28820a5b33eb570024aa29b0509763b3034e75a3ab6f9be2f38`.

