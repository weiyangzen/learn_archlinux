# Research: sources/desktop/plasma-desktop/kcms/mouse/misc/cursor_large_black.pcf.gz

Source group: `group-011896-4641c08534ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/CMakeLists.txt`
- **Purpose:** Installs static mouse KCM assets (preview images and bitmap cursor font files) into KDE data directories.
- **Important symbols/config:** Uses `install(FILES ...)` with `DESTINATION ${KDE_INSTALL_DATADIR}/kcmmouse/pics` for `mouse_rh.png`, `mouse_lh.png`, and `${KDE_INSTALL_DATADIR}/kcmmouse` for `cursor_*.pcf.gz`.
- **Dependencies:** CMake + KDE install dir variables (`KDE_INSTALL_DATADIR`), and presence of listed files in this directory.
- **Integration role:** Packaging/deployment glue for KCM Mouse module resources.
- **Risks:** Missing/renamed files break install; destination mismatch can make KCM previews or cursor resources unavailable at runtime.
- **Study notes:** No build logic here, only data installation; asset provenance is elsewhere.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/consoleUserPerms`
- **Purpose:** Legacy hotplug helper script that grants USB device access to the current console owner.
- **Important symbols/config:** Reads env vars `ACTION` and `DEVICE`; checks `/var/run/console.lock` then `/var/lock/console.lock`; uses `chmod/chown` sequence (`0000` -> `chown` -> `0600`).
- **Dependencies:** Bash, hotplug infrastructure, PAM console lock-file behavior, Linux device node permissions.
- **Integration role:** Historical runtime permission bridge for mouse/USB input devices in non-udev era setups.
- **Risks:** Security-sensitive permission changes; relies on deprecated stacks (`hotplug`, `pam_console`, `usbdevfs`); potential no-op on modern systems.
- **Study notes:** Treat as compatibility artifact unless repo has explicit support for legacy hotplug workflows.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/cursor_large.bdf`
- **Purpose:** Source bitmap font (BDF) for large cursor glyphs/icons.
- **Important symbols/config:** `STARTFONT 2.1`, `FONT cursor`, `SIZE 47 78 78`, `FONTBOUNDINGBOX ...`, `CHARS 154`; many glyph blocks (`STARTCHAR`, `ENCODING`, `DWIDTH`, `BBX`, `BITMAP`).
- **Dependencies:** X11 bitmap font toolchain (e.g., BDF→PCF conversion), consumers expecting this cursor font encoding layout.
- **Integration role:** Likely upstream source used to generate installed `cursor_large_*.pcf.gz` artifacts.
- **Risks:** Manual edits are error-prone; repeated glyph labels and dense encoding table can cause mapping mistakes; format is legacy and hard to validate by eye.
- **Study notes:** If changing cursor visuals, edit in a BDF-aware tool and regenerate PCF artifacts deterministically.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/cursor_large_black.pcf.gz`
- **Purpose:** Compressed PCF bitmap cursor font variant (black theme).
- **Important symbols/config:** Binary gzip payload; filename indicates large-size black cursor set.
- **Dependencies:** Runtime/font loader support for `.pcf.gz`.
- **Integration role:** Installed runtime asset referenced by mouse KCM packaging.
- **Risks:** Binary blob not human-reviewable in this form; drift risk if source BDF changes but PCF not regenerated.
- **Study notes:** Verify generation pipeline and checksum consistency against BDF sources.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/cursor_large_white.pcf.gz`
- **Purpose:** Compressed PCF bitmap cursor font variant (white theme), large size.
- **Important symbols/config:** Binary gzip payload only visible.
- **Dependencies:** Same as other PCF cursor assets.
- **Integration role:** Theme/contrast counterpart to black large cursor set.
- **Risks:** Same regeneration/traceability concerns as other binary font artifacts.
- **Study notes:** Keep naming and install path aligned with KCM expectations.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/cursor_small_white.pcf.gz`
- **Purpose:** Compressed PCF bitmap cursor font variant (white theme), small size.
- **Important symbols/config:** Binary gzip payload only visible.
- **Dependencies:** PCF-capable consumer path in desktop stack.
- **Integration role:** Small-size cursor asset for accessibility/preference options.
- **Risks:** No text-diff visibility; risk of accidental stale or mismatched size variant.
- **Study notes:** Confirm whether a small black counterpart exists elsewhere or intentionally omitted.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/mouse_lh.png`
- **Purpose:** Raster image asset for left-handed mouse orientation preview.
- **Important symbols/config:** PNG includes `tEXtSoftware=www.inkscape.org`, suggesting Inkscape-authored/exported asset.
- **Dependencies:** None beyond image loading in KCM UI.
- **Integration role:** Installed preview graphic (`kcmmouse/pics`) used in settings UI.
- **Risks:** Raster-only edits can degrade quality; may diverge from SVG source.
- **Study notes:** Prefer editing vector source (`mouse_lh.svgz`) then re-export PNG to avoid drift.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/mouse_lh.svgz`
- **Purpose:** Compressed SVG source for left-handed mouse illustration.
- **Important symbols/config:** Binary gzip-compressed SVG; filename and paired PNG indicate source-of-truth candidate.
- **Dependencies:** SVG tooling that supports `.svgz` (Inkscape, librsvg, etc.).
- **Integration role:** Likely editable master asset for generating `mouse_lh.png`.
- **Risks:** Not directly reviewable in compressed form; source/export mismatch risk.
- **Study notes:** Decompress for textual diff/review when auditing visual changes.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/mouse_rh.png`
- **Purpose:** Raster image asset for right-handed mouse orientation preview.
- **Important symbols/config:** PNG with Inkscape software metadata, analogous to LH version.
- **Dependencies:** UI image loading only.
- **Integration role:** Installed preview graphic shown in mouse KCM.
- **Risks:** Potential inconsistency with corresponding SVG source or LH counterpart.
- **Study notes:** Validate LH/RH pair symmetry after any asset update.

### `sources/desktop/plasma-desktop/kcms/mouse/misc/mouse_rh.svgz`
- **Purpose:** Compressed SVG source for right-handed mouse illustration.
- **Important symbols/config:** Binary gzip-compressed SVG payload.
- **Dependencies:** `.svgz`-aware vector tooling.
- **Integration role:** Likely source asset used to produce `mouse_rh.png`.
- **Risks:** Compressed binary blocks code review visibility; easy to miss unintended visual diffs.
- **Study notes:** For maintainability, keep documented export steps from SVGZ to PNG and verify install list includes the expected outputs.

