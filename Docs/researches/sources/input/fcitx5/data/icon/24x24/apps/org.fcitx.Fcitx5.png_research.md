# Research: sources/input/fcitx5/data/icon/24x24/apps/org.fcitx.Fcitx5.png

Source group: `group-022548-0f15e3abe10b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/input/fcitx5/data/icon/24x24/apps/fcitx.png](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/data/icon/24x24/apps/fcitx.png)
- **Purpose**: Alias icon path for the `fcitx` app name at 24x24.
- **Important symbols/config**: This path is a **symbolic link** to `org.fcitx.Fcitx5.png`; SHA-256 matches target bytes (`6e21077207f0e487319e7eef188d143c8e96027a5853b81ef48cbc8188f049de`).
- **Dependencies**: Relies on filesystem symlink resolution plus standard PNG decoding in icon/theme loaders.
- **Integration role**: Provides compatibility between legacy/common app name (`fcitx`) and desktop-ID-style name (`org.fcitx.Fcitx5`) without duplicating image data.
- **Risks**: Packaging/copy steps that dereference or drop symlinks can break one lookup path or create unintended duplication.
- **Study notes**: Treat as pointer-only asset; content analysis belongs to the target file.

### FILE: [sources/input/fcitx5/data/icon/24x24/apps/org.fcitx.Fcitx5.png](/home/sansha/Github/learn_archlinux/sources/input/fcitx5/data/icon/24x24/apps/org.fcitx.Fcitx5.png)
- **Purpose**: Canonical 24x24 RGBA icon bitmap for Fcitx5 app identity.
- **Important symbols/config**:
  - PNG signature valid.
  - `IHDR`: `24x24`, bit depth `8`, color type `6` (RGBA), compression `0`, filter `0`, interlace `0`.
  - `sBIT`: `8,8,8,8`.
  - `pHYs`: `xppm=665`, `yppm=665`, unit `1` (meter).
  - `tEXt`: `Software=www.inkscape.org`.
  - Single `IDAT` chunk length `1225`, then `IEND`.
- **Dependencies**: Standard PNG readers/renderers; no external palette/profile chunks observed in this chunk view.
- **Integration role**: Source bitmap consumed by icon loaders for app menus/launchers; also reused via symlink by `fcitx.png`.
- **Risks**: Binary asset is not diff-friendly; visual regressions are hard to detect without image-aware checks/screenshots.
- **Study notes**: This work item is a binary chunk view, so semantic/UI meaning of the artwork itself cannot be inferred beyond metadata.

