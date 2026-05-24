# Research: sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-192.png

Source group: `group-029553-1b61c6b57f25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-base.svg`
- **Purpose**: Master vector source for the libvirt logo artwork used to generate square raster variants.
- **Important symbols/config**:
  - Canvas: `width/height=360`, `viewBox=95.249999`.
  - Strong Inkscape provenance (`inkscape:*`, `sodipodi:*` metadata), implying this is edited in Inkscape.
  - Large `<defs>` block with reusable **filters**, **masks**, and **gradients** (`filter5799-3-6`, `filter6162-1`, `mask3913-3-0`, `linearGradient7012`, etc.).
  - Main artwork is nested under transformed groups (`g4988-0-1`, `g5736-0-0`) and many `<path>` elements; includes stylized geometric plate + repeated emblem motifs.
  - Contains empty `<text>/<tspan>` elements (likely editor residue).
- **Dependencies**: SVG renderer support for filters/masks/gradients; Inkscape for faithful editing and round-tripping.
- **Integration role**: Source-of-truth logo asset in docs branding; likely exported into PNG sizes in same directory.
- **Risks**:
  - Complex filters/masks can render differently across toolchains.
  - Auto-generated IDs and nested transforms make manual edits fragile.
  - Empty text nodes add noise and can confuse diff/review.
- **Study notes**: If branding updates are needed, edit this file first, then regenerate PNG derivatives; verify export reproducibility and renderer consistency.

---

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-square-128.png`
- **Purpose**: Pre-rendered 128x128 square logo bitmap.
- **Important symbols/config**:
  - PNG header indicates RGBA (`IHDR`, color type 6), square dimensions 128x128.
  - Includes standard metadata chunks (`bKGD`, `pHYs`, `tIME`).
- **Dependencies**: Any PNG-capable renderer; no code/runtime dependency.
- **Integration role**: Small-size icon usage (docs pages, listings, possibly favicon-like contexts).
- **Risks**:
  - Binary-only diffs are opaque.
  - Potential drift from `logo-base.svg` if not regenerated from source.
  - Possible size/optimization inefficiency if uncompressed export settings vary.
- **Study notes**: Treat as derived artifact; compare visually against SVG and other size variants after changes.

---

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-square-192.png`
- **Purpose**: Pre-rendered 192x192 square logo bitmap.
- **Important symbols/config**:
  - PNG RGBA, dimensions 192x192.
  - Same metadata pattern as other PNG exports.
- **Dependencies**: PNG rendering support only.
- **Integration role**: Mid-size asset (higher-density displays / app-style icon slots).
- **Risks**: Same as other raster derivatives (source drift, non-reviewable binary changes).
- **Study notes**: Keep export parameters aligned with other sizes to maintain color/edge consistency.

---

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-square-256.png`
- **Purpose**: Pre-rendered 256x256 square logo bitmap.
- **Important symbols/config**:
  - PNG RGBA, dimensions 256x256.
  - Carries chunk metadata including timestamp.
- **Dependencies**: PNG decoder support.
- **Integration role**: Larger static branding image where sharper raster output is needed.
- **Risks**:
  - Larger binary footprint.
  - If generated independently, anti-aliasing/color differences can appear across sizes.
- **Study notes**: Prefer automated export pipeline from SVG to avoid manual inconsistencies.

---

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-square-96.png`
- **Purpose**: Pre-rendered 96x96 square logo bitmap.
- **Important symbols/config**:
  - PNG RGBA, dimensions 96x96.
- **Dependencies**: PNG-capable clients.
- **Integration role**: Compact icon contexts and lower-resolution placements.
- **Risks**:
  - Fine details may lose clarity at this size.
  - Binary update review remains difficult.
- **Study notes**: Visual QA at actual display scale is important; ensure legibility of emblem details.

---

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-128.png`
- **Purpose**: 128x128 “powered” variant of square logo (branding variant distinct from base square set).
- **Important symbols/config**:
  - PNG RGBA, dimensions 128x128.
  - Naming indicates semantic variant, not just size variant.
- **Dependencies**: PNG rendering only.
- **Integration role**: Used where “powered” branding is required in docs/assets.
- **Risks**:
  - Variant confusion (base vs powered) during integration.
  - Potential mismatch with non-powered assets if updated out-of-sync.
- **Study notes**: Track variant usage explicitly in docs/templates to avoid accidental substitution.

---

### FILE: `sources/virtualization-containers/libvirt/docs/logos/logo-square-powered-192.png`
- **Purpose**: 192x192 “powered” square logo variant.
- **Important symbols/config**:
  - PNG RGBA, dimensions 192x192.
- **Dependencies**: PNG-capable rendering environments.
- **Integration role**: Higher-resolution counterpart to powered 128 asset.
- **Risks**:
  - Same variant-sync and binary-diff issues as other powered/non-powered PNGs.
  - Inconsistent deployment if consumers hardcode one size only.
- **Study notes**: Confirm consumers pick size-appropriate powered assets and keep both powered sizes regenerated together.

