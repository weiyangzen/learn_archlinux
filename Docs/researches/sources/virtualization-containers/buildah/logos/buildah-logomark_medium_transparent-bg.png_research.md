# Research: sources/virtualization-containers/buildah/logos/buildah-logomark_medium_transparent-bg.png

Source group: `group-027285-02be415d972c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/logos/buildah-logo_medium_transparent-bg.png`
- **Purpose:** Full Buildah logo asset, medium size, transparent background (from filename).
- **Important symbols/config:** PNG `IHDR` present; `color type 6` (RGBA, 8-bit), `sBIT`, `pHYs`, and `tEXt Software=www.inkscape.org`.
- **Dependencies:** Any consumer that loads raster PNG + alpha (docs site, README renderer, packaging assets).
- **Integration role:** Likely default medium wordmark for light/dark-agnostic placement because background is transparent.
- **Risks:** Binary/non-diffable asset; no embedded licensing/source-vector metadata visible in snippet.
- **Study notes:** Validate against other medium variants for exact pixel parity and whether this is the canonical medium export.

### `sources/virtualization-containers/buildah/logos/buildah-logo_reverse_large.png`
- **Purpose:** Reverse (usually light-on-dark) full logo, large size.
- **Important symbols/config:** PNG RGBA; `IHDR` indicates large dimensions (approx `885x281`), Inkscape software tag.
- **Dependencies:** Surfaces with dark backgrounds and sufficient space; PNG alpha-capable renderers.
- **Integration role:** Hero/header usage where reverse contrast is required.
- **Risks:** Large binary increases repo weight; easy to accidentally use on light backgrounds.
- **Study notes:** Confirm contrast policy and where reverse assets are referenced in docs/theme code.

### `sources/virtualization-containers/buildah/logos/buildah-logo_reverse_medium.png`
- **Purpose:** Medium reverse full logo variant.
- **Important symbols/config:** PNG RGBA with Inkscape metadata; medium geometry (same class as other medium full-logo files).
- **Dependencies:** Dark-background placements; PNG-capable pipelines.
- **Integration role:** Mid-size reverse wordmark for cards/section headers.
- **Risks:** Variant confusion with non-reverse medium assets.
- **Study notes:** Check naming-to-usage mapping to avoid wrong contrast asset in templates.

### `sources/virtualization-containers/buildah/logos/buildah-logo_reverse_small.png`
- **Purpose:** Small reverse full logo variant.
- **Important symbols/config:** PNG RGBA; `IHDR` small footprint (about `261x83`), Inkscape tag.
- **Dependencies:** Tight UI slots on dark backgrounds.
- **Integration role:** Compact reverse wordmark (badges/nav/footer).
- **Risks:** Reduced legibility at very small render sizes; reverse misuse on light backgrounds.
- **Study notes:** Test real rendered size in README/mobile contexts.

### `sources/virtualization-containers/buildah/logos/buildah-logo_small.png`
- **Purpose:** Small standard full logo (non-reverse).
- **Important symbols/config:** PNG RGBA, Inkscape export metadata, small dimensions (~`261x83`).
- **Dependencies:** Light/neutral backgrounds, PNG alpha rendering.
- **Integration role:** Default compact wordmark.
- **Risks:** Could be visually similar to reverse in file lists; accidental swaps are likely.
- **Study notes:** Add/verify preview sheet or manifest that pairs each variant with intended background.

### `sources/virtualization-containers/buildah/logos/buildah-logo_small_transparent-bg.png`
- **Purpose:** Small full logo with transparent background.
- **Important symbols/config:** PNG RGBA; small width differs slightly from `buildah-logo_small` (about `260x83` vs `261x83`).
- **Dependencies:** Alpha-aware render targets.
- **Integration role:** Small wordmark where background must show through.
- **Risks:** 1px size mismatch can cause alignment jitter in automated layout.
- **Study notes:** Decide which “small” file is canonical and document expected dimensions.

### `sources/virtualization-containers/buildah/logos/buildah-logomark_large.png`
- **Purpose:** Large **logomark-only** asset (icon without wordmark).
- **Important symbols/config:** PNG RGBA, square-like large canvas (approx `250x250`), Inkscape tag.
- **Dependencies:** Icon placements, social/branding contexts, alpha support.
- **Integration role:** Mark-only usage where full wordmark is too wide.
- **Risks:** Brand inconsistency if mixed with wordmark assets without rules.
- **Study notes:** Verify minimum size and spacing guidance for mark-only usage.

### `sources/virtualization-containers/buildah/logos/buildah-logomark_large_transparent-bg.png`
- **Purpose:** Large logomark with transparent background.
- **Important symbols/config:** PNG RGBA; same large class as non-transparent counterpart, Inkscape metadata.
- **Dependencies:** Transparent compositing over varied backgrounds.
- **Integration role:** Flexible large icon placement (slides, docs, overlays).
- **Risks:** Potential duplicate/near-duplicate with non-transparent variant if both already contain alpha.
- **Study notes:** Compare binary/visual diff to determine whether both files are necessary.

### `sources/virtualization-containers/buildah/logos/buildah-logomark_medium.png`
- **Purpose:** Medium logomark-only asset.
- **Important symbols/config:** PNG RGBA; `IHDR` about `100x98`; Inkscape software chunk.
- **Dependencies:** UI icon slots, PNG alpha.
- **Integration role:** Mid-size icon for docs/components.
- **Risks:** Non-square medium dimensions can break assumptions in square icon containers.
- **Study notes:** Check if consumers preserve aspect ratio rather than forcing square crop.

### `sources/virtualization-containers/buildah/logos/buildah-logomark_medium_transparent-bg.png`
- **Purpose:** Medium logomark with transparent background.
- **Important symbols/config:** PNG RGBA; same nominal dimensions as medium logomark (`100x98`), Inkscape metadata.
- **Dependencies:** Alpha-capable renderers/compositors.
- **Integration role:** Medium icon for non-solid backgrounds.
- **Risks:** Variant sprawl; easy to reference inconsistent files.
- **Study notes:** Keep a single lookup table (size + reverse + transparency) to reduce mistakes.

### `sources/virtualization-containers/buildah/logos/buildah-logomark_small.png`
- **Purpose:** Small logomark-only asset.
- **Important symbols/config:** PNG RGBA; `IHDR` about `50x49`; Inkscape metadata.
- **Dependencies:** Small icon slots/favicons/docs badges.
- **Integration role:** Compact brand mark.
- **Risks:** Detail loss at tiny display scales.
- **Study notes:** Verify whether a true favicon/ICO/SVG source is also maintained elsewhere.

### `sources/virtualization-containers/buildah/logos/buildah-logomark_small_transparent-bg.png`
- **Purpose:** Small transparent-background logomark.
- **Important symbols/config:** PNG RGBA; same small class dimensions (`50x49`), Inkscape tag.
- **Dependencies:** Transparent compositing in very small UI elements.
- **Integration role:** Smallest flexible mark variant.
- **Risks:** Anti-aliasing/fringing can appear on high-contrast backgrounds.
- **Study notes:** Run pixel-level check on dark and light backgrounds to confirm edge quality.

---

**Cross-file observation:** These files form a systematic matrix by `{logo vs logomark} × {reverse/normal} × {large/medium/small} × {transparent/non-transparent}`. Main maintenance risk is variant confusion and duplicated exports without a single canonical manifest.

