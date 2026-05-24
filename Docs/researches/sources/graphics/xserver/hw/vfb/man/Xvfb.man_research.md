# Research: sources/graphics/xserver/hw/vfb/man/Xvfb.man

Source group: `group-022368-c612263d738f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/vfb/man/Xvfb.man`

### Purpose
Man page for `Xvfb` (virtual framebuffer X server). It documents how to run an X11 server without physical display/input hardware, mainly for testing and headless rendering workflows.

### Important Symbols / Configuration
- Command synopsis: `Xvfb [option] ...`
- Key options:
  - `-screen <screennum> <WxHxD>`: define screen geometry/depth (default only screen 0, `1280x1024x24`).
  - `-pixdepths <list>`: add supported pixmap depths (1..32) beyond screen-implied depths.
  - `-fbdir <dir>`: store framebuffer as mmap-backed files (`Xvfb_screen<n>`) in xwd format.
  - `-shmem`: place framebuffer in SysV shared memory; prints segment IDs; xwd format.
  - Fallback memory mode: `malloc()` when neither `-fbdir` nor `-shmem` is used.
  - `-linebias <n>`: line rasterization bias bitmask (references `Xserver/mi/miline.h`).
  - `-blackpixel`, `-whitepixel`: override black/white pixel values.
- Files contract under `-fbdir`:
  - `<framebuffer-directory>/Xvfb_screen<n>` one per screen, directly copyable as full-screen snapshots.

### Dependencies
- Runtime/platform features:
  - `mmap`/`msync` required for `-fbdir`.
  - System V shared memory required for `-shmem`.
- Cross-doc and tooling refs:
  - `Xserver(1)` for common server options.
  - `xwd(1)`, `xwud(1)`, `XWDFile.h` for framebuffer format/viewing.
  - Internal rasterization detail: `Xserver/mi/miline.h`.

### Integration Role
- Serves as the operator-facing interface spec for the `hw/vfb` backend.
- Establishes behavioral expectations used by test harnesses/CI/headless jobs (display numbering, screen setup, framebuffer export semantics).
- Bridges implementation and ecosystem tools by declaring xwd-compatible framebuffer outputs.

### Risks / Caveats
- Platform-conditional options may silently be unavailable depending on OS capabilities (`mmap`/SysV SHM).
- Large/deep screen configs can consume substantial memory in all modes (`malloc`, mmap files, SHM).
- Nonstandard depths via `-pixdepths` may expose client/server edge cases.
- `-linebias` is developer-centric and can alter thin-line rendering behavior in subtle ways.

### Study Notes
- Treat this page as contract-level documentation rather than implementation detail.
- For behavioral validation, pair examples with `xwud -in <fbfile>` workflow.
- If researching rendering differences, follow the pointer to `mi/miline.h` and fb rasterization paths.
- Snapshot mechanism under `-fbdir` is notable: framebuffer file already includes cursor in xwd output.

