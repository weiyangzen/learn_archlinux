# Research: sources/arch-packaging/archinstall/docs/flowcharts/BlockDeviceSelection.svg

## Purpose
- Visualizes the block-device selection decision flow in Archinstall documentation.
- Captures branching logic from initial device selection through mount selection, filesystem selection, and boot cleanup safeguards.

## Important Symbols And Config
- File type: SVG 1.1 diagram export (draw.io-style structure with `foreignObject` plus fallback `<text>` labels).
- Canvas/meta: `width="521"`, `height="546"`, `viewBox="-0.5 -0.5 521 546"`.
- Visual language:
- `rect` rounded boxes: process steps (`Select BlockDevices`, `Encrypt Root`, `Select Root FIlesystem`, `Mount Partitions`).
- diamond-like `path` nodes: decisions (`Empty Selection`, `Multiple BD's`, `Contains Partitions`, `Old /boot has content`, `Wipe /Boot`, `Clear old systemd-boot files`).
- edge labels: `Yes`, `No`, `Yes / No` driving branch semantics.
- Styling constants reused broadly:
- Stroke color `#788aa3`, fill `#b2c9ab`, text color `#46495d`, Helvetica font.
- Dashed connector from `Mount Partitions` to `Install on /mnt` indicates contextual/adjacent phase instead of strict linear step.

## Dependencies
- No runtime code dependency; this is static documentation content.
- Tooling dependency implied: exported from diagrams.net/draw.io (footer fallback link references draw.io SVG export compatibility FAQ).
- Rendering dependency: best fidelity in SVG viewers supporting `foreignObject`; fallback text exists for reduced-support viewers.

## Integration Role
- Lives under `archinstall/docs/flowcharts`, so it functions as contributor/user documentation for storage setup logic.
- Likely paired with Markdown/reStructuredText docs that explain partitioning/mount workflows and boot preservation behavior.
- Acts as a high-level cross-step map connecting `Select BlockDevices` to later `Mount Partitions` and boot-file cleanup concerns.

## Risks And Maintenance Notes
- Text/support risk: mixed `foreignObject` + fallback text can render inconsistently in some SVG pipelines.
- Terminology quality risk: typo/casing inconsistency (`FIlesystem`) and abbreviated labels (`BD's`) can propagate confusion.
- Behavioral drift risk: diagram can become stale if installer logic changes but visual flow is not updated.
- Structural edit risk: hand-editing SVG `path` geometries is fragile; source `.drawio` should remain authoritative.

## Study Notes
- Core flow interpretation:
- Start at `Select BlockDevices`.
- If selection empty, loop back to selection.
- If not empty, check for multiple devices; if yes, choose mountpoints (`/boot`, `/`, optional mounts).
- Then evaluate existing partitions and existing `/boot` content.
- If required, wipe `/boot` and clear old `systemd-boot` files.
- Proceed through `Select Root FIlesystem` and `Encrypt Root` before linking to `Mount Partitions` context.
- Diagram intentionally blends strict decisions with contextual process handoff to installation-on-`/mnt` stage.
