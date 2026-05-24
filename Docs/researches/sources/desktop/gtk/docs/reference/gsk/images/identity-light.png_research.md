# Research: sources/desktop/gtk/docs/reference/gsk/images/identity-light.png

Source group: `group-010418-f7b5545c450c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gtk/docs/reference/gsk/images/gamma-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/gamma-dark.png)
- **Purpose:** Dark-mode raster for the GSK “gamma” illustration set.
- **Important data:** Binary PNG only (no editable vector geometry in-file from this chunk).
- **Integration:** Used as a static doc asset, likely paired with `gamma-light.png` via color-scheme image switching.
- **Risks / study notes:** Hard to diff/review semantically; no visible source SVG here, so conceptual edits are expensive.

### [sources/desktop/gtk/docs/reference/gsk/images/gamma-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/gamma-light.png)
- **Purpose:** Light-mode companion to `gamma-dark.png`.
- **Important data:** PNG raster payload; no human-readable drawing primitives in this chunk.
- **Integration:** Theme pair for the same doc example.
- **Risks / study notes:** Keep synchronized with dark variant; binary-only review.

### [sources/desktop/gtk/docs/reference/gsk/images/identity-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/identity-dark.png)
- **Purpose:** Dark-mode image for the GSK “identity” example.
- **Important data:** PNG raster; no exposed vector source in this file.
- **Integration:** Paired with `identity-light.png` in docs.
- **Risks / study notes:** Visual regressions are hard to detect via text diffs.

### [sources/desktop/gtk/docs/reference/gsk/images/identity-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/identity-light.png)
- **Purpose:** Light-mode companion to `identity-dark.png`.
- **Important data:** Binary PNG only.
- **Integration:** Static reference-doc image.
- **Risks / study notes:** Must be maintained in lockstep with dark variant.

### [sources/desktop/gtk/docs/reference/gsk/images/join-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/join-dark.png)
- **Purpose:** Dark-mode “line join styles” illustration.
- **Important data:** PNG includes EXIF/ICC/XMP metadata; created with **GIMP 2.10.34** on Linux (timestamp visible in XMP).
- **Integration:** Rendered in GSK docs for line-join semantics.
- **Risks / study notes:** Embedded metadata can cause noisy diffs; likely derived from `join.svg` but edited/exported separately.

### [sources/desktop/gtk/docs/reference/gsk/images/join-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/join-light.png)
- **Purpose:** Light-mode companion for join-style docs.
- **Important data:** Also contains EXIF/ICC/XMP; GIMP-generated metadata present.
- **Integration:** Theme pair with `join-dark.png`.
- **Risks / study notes:** Ensure style parity across variants; metadata churn risk.

### [sources/desktop/gtk/docs/reference/gsk/images/join.svg](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/join.svg)
- **Purpose:** Editable source drawing for join-style examples.
- **Important symbols/config:** Multiple `path*` elements with different stroke configs; helper overlays use thin `stroke-width:0.2`; explicit `stroke-linejoin` variants (including bevel/round) are encoded in style.
- **Dependencies/integration:** Inkscape-authored source likely used to produce raster dark/light assets.
- **Risks / study notes:** Style duplication across many paths invites drift; keep raster exports regenerated from this source to avoid mismatch.

### [sources/desktop/gtk/docs/reference/gsk/images/levels-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/levels-dark.png)
- **Purpose:** Dark-mode “levels” illustration.
- **Important data:** PNG raster only in this chunk.
- **Integration:** Static GSK docs asset with a light counterpart.
- **Risks / study notes:** Binary-only maintenance; no visible editable source in group.

### [sources/desktop/gtk/docs/reference/gsk/images/levels-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/levels-light.png)
- **Purpose:** Light-mode companion to `levels-dark.png`.
- **Important data:** PNG raster.
- **Integration:** Theme-aware documentation image.
- **Risks / study notes:** Needs visual consistency with dark version.

### [sources/desktop/gtk/docs/reference/gsk/images/line-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/line-dark.png)
- **Purpose:** Dark-mode line-segment/stroke demo image.
- **Important data:** PNG with EXIF/ICC/XMP metadata; GIMP 2.10/Linux save metadata visible.
- **Integration:** Likely rendered for stroke/line-related API docs.
- **Risks / study notes:** Metadata churn and binary diffs obscure meaningful visual changes.

### [sources/desktop/gtk/docs/reference/gsk/images/line-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/line-light.png)
- **Purpose:** Light-mode companion to `line-dark.png`.
- **Important data:** PNG includes Inkscape software tag in chunk shown.
- **Integration:** Theme pair for line docs.
- **Risks / study notes:** Toolchain differs from dark variant (Inkscape tag vs GIMP metadata), so output parity should be checked manually.

### [sources/desktop/gtk/docs/reference/gsk/images/line.svg](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/line.svg)
- **Purpose:** Editable source for line-example figure.
- **Important symbols/config:** `path5` is the main black line; `path4`/`path4-8` are guide segments (solid + dashed); endpoint circles encode semantic points.
- **Dependencies/integration:** Inkscape source with export hints (`inkscape:export-filename="line-light.png"`).
- **Risks / study notes:** If dark PNG is manually edited elsewhere, SVG/raster drift is likely.

### [sources/desktop/gtk/docs/reference/gsk/images/linear-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/linear-dark.png)
- **Purpose:** Dark-mode “linear” illustration (likely linear interpolation/gradient behavior by naming).
- **Important data:** Binary PNG payload.
- **Integration:** Used in GSK reference image set with a light companion.
- **Risks / study notes:** Semantics inferred from filename only; verify against rendered docs when auditing meaning.

### [sources/desktop/gtk/docs/reference/gsk/images/linear-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/linear-light.png)
- **Purpose:** Light-mode companion to `linear-dark.png`.
- **Important data:** PNG raster only.
- **Integration:** Theme pair asset.
- **Risks / study notes:** Keep aligned visually with dark version; source vector not present in this work item.

### [sources/desktop/gtk/docs/reference/gsk/images/path-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/path-dark.png)
- **Purpose:** Dark-mode path-geometry illustration.
- **Important data:** PNG with EXIF/ICC/XMP metadata; GIMP save metadata visible.
- **Integration:** Used alongside `path-light.png` for GSK path docs.
- **Risks / study notes:** Binary-only diffs; likely generated from `path.svg` but not guaranteed to be in sync.

### [sources/desktop/gtk/docs/reference/gsk/images/path-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/path-light.png)
- **Purpose:** Light-mode path illustration.
- **Important data:** PNG with software metadata (Inkscape tag visible).
- **Integration:** Theme pair with `path-dark.png`.
- **Risks / study notes:** Mixed authoring tools across variants can introduce subtle mismatch.

### [sources/desktop/gtk/docs/reference/gsk/images/path.svg](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/path.svg)
- **Purpose:** Editable path-demo source figure.
- **Important symbols/config:** `path1` is a multi-segment curved path (`c` commands), `path3` is a polyline; many red control/anchor circles (`path2*`) mark points.
- **Dependencies/integration:** Inkscape file with export hint to `path-dark.png`.
- **Risks / study notes:** Contains duplicate/overlapping circle nodes at same coordinates (`path2-8` variants), which can confuse maintenance.

### [sources/desktop/gtk/docs/reference/gsk/images/quad-dark.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/quad-dark.png)
- **Purpose:** Dark-mode quadratic-curve/stroke illustration.
- **Important data:** PNG with EXIF/ICC/XMP metadata from GIMP.
- **Integration:** Companion to `quad-light.png` in docs.
- **Risks / study notes:** Confirm semantic alignment with `quad.svg` (name suggests quadratic but raster alone is opaque).

### [sources/desktop/gtk/docs/reference/gsk/images/quad-light.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/quad-light.png)
- **Purpose:** Light-mode companion for quad illustration.
- **Important data:** PNG with XMP metadata.
- **Integration:** Theme pair.
- **Risks / study notes:** Same binary-diff limitations; check consistency with dark asset and source SVG.

### [sources/desktop/gtk/docs/reference/gsk/images/quad.svg](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/quad.svg)
- **Purpose:** Editable source for “quad” example.
- **Important symbols/config:** Main curve is `path5` using SVG `C` command; helper `path6` shows control polygon; circles mark endpoints/control points.
- **Dependencies/integration:** Inkscape-authored; expected source for raster exports.
- **Risks / study notes:** Metadata mismatch indicates copy/reuse: `sodipodi:docname="path.svg"` and export filename points to `path-dark.png`, which is likely accidental and can misroute exports.

### [sources/desktop/gtk/docs/reference/gsk/images/stroke-miter.png](/home/sansha/Github/learn_archlinux/sources/desktop/gtk/docs/reference/gsk/images/stroke-miter.png)
- **Purpose:** Raster illustration for miter join/miter-limit behavior.
- **Important data:** PNG with EXIF/ICC/XMP metadata; GIMP/Linux timestamped save present.
- **Integration:** Reference image in stroke-related GSK docs.
- **Risks / study notes:** No SVG source included in this work item; if behavior docs change, reproducing exact figure may be difficult without original vector/edit file.

