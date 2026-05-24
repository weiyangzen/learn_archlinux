# Research: sources/base-system/systemd/docs/assets/systemd-boot-menu.png

Source group: `group-008423-0258e271f032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/docs/assets/f17boot.png`

- **Purpose**: Raster screenshot used as an “actual screenshot” reference in boot-debugging docs.
- **Important symbols/config**:
  - PNG, `720x193`, `8-bit RGB` (no alpha).
  - Notable chunks in header: `IHDR`, `bKGD`, `pHYs` (`2835x2835` px/m, effectively 72 DPI), `tIME` (`2012-05-28 14:50:07` UTC), `IDAT`.
- **Dependencies**:
  - Referenced from `sources/base-system/systemd/docs/DEBUGGING.md` via `../assets/f17boot.png`.
  - Rendered by the docs site/static markdown pipeline; no code/runtime dependency.
- **Integration role**: Visual evidence in troubleshooting guidance (“systemd is running” style boot messages).
- **Risks**:
  - Old screenshot timestamp/content can become historically stale vs current distro/systemd behavior.
  - Binary asset: diffs are opaque in normal code review.
- **Study notes**:
  - Name suggests Fedora 17-era context; treat as illustrative, not normative UI output.
  - If replaced, keep similar aspect ratio to avoid layout shifts in markdown rendering.

### `sources/base-system/systemd/docs/assets/systemd-boot-menu.png`

- **Purpose**: Screenshot illustrating the `systemd-boot` on-screen menu in boot manager documentation.
- **Important symbols/config**:
  - PNG, `802x633`, `8-bit RGBA`.
  - Chunks seen near header: `IHDR`, `sBIT` (`8/8/8/8`), `tEXt Software=gnome-screenshot`, `IDAT`.
- **Dependencies**:
  - Referenced from `sources/base-system/systemd/docs/BOOT.md` via `/assets/systemd-boot-menu.png`.
- **Integration role**: Anchors the explanatory text about key handling/menu behavior with a concrete UI image.
- **Risks**:
  - Absolute asset path (`/assets/...`) can be fragile for subpath-hosted docs.
  - Screenshot may drift from current `systemd-boot` visuals/options over time.
  - Binary reviewability limitations (hard to inspect incremental changes).
- **Study notes**:
  - Presence of `gnome-screenshot` metadata indicates desktop capture workflow.
  - Keep alpha channel only if needed; otherwise RGB could reduce size.

### `sources/base-system/systemd/docs/assets/systemd-logo.svg`

- **Purpose**: Reusable vector logo sprite for docs header branding.
- **Important symbols/config**:
  - Root symbol id: `id="systemd-logo"`, `width="202" height="26" viewBox="0 0 202 26"`.
  - Main glyph paths use `fill="currentColor"` (theme/inherited color driven).
  - Accent marks: green triangle and circle with `fill="#30d475"`.
  - SPDX comment present: `LGPL-2.1-or-later`.
- **Dependencies**:
  - Used by `sources/base-system/systemd/docs/_includes/header.html`:
    - `<use href="/assets/systemd-logo.svg#systemd-logo"/>`
- **Integration role**: Central brand asset consumed as an external SVG symbol in the shared site header include.
- **Risks**:
  - External `<use href="/assets/...">` depends on absolute path and browser/CSP handling.
  - `currentColor` ties logo visibility to surrounding CSS color; poor contrast is possible in some themes.
- **Study notes**:
  - Because it is vector + symbolized by `id`, it is suitable for reuse/scaling without raster variants.
  - Header include hardcodes matching `width/height/viewBox`; changes to SVG geometry should stay aligned with include expectations.

