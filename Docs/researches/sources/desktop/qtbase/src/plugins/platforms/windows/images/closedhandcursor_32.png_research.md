# Research: sources/desktop/qtbase/src/plugins/platforms/windows/images/closedhandcursor_32.png

Source group: `group-014633-e7ccc4f11bc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/closedhandcursor_32.png`
- **Purpose:** 32x32 Windows “closed hand” cursor asset (grab/grabbing state).
- **Important data:** PNG, `IHDR` shows 32x32, 8-bit, color type 4 (grayscale+alpha).
- **Dependencies:** Consumed by Qt Windows platform plugin cursor-loading path; decoded through Qt image stack/libpng.
- **Integration role:** Baseline 1x cursor size for standard-DPI displays.
- **Risks:** If hotspot is defined externally, visual alignment depends on matching code-side hotspot constants.
- **Study notes:** No metadata chunks beyond core image chunks; behavior is filename-driven.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/closedhandcursor_48.png`
- **Purpose:** 48x48 variant of closed-hand cursor.
- **Important data:** PNG 48x48, 8-bit, color type 4.
- **Dependencies:** Same cursor pipeline as 32px variant.
- **Integration role:** Mid/high DPI bucket to reduce scaling artifacts.
- **Risks:** Mismatch with other size variants can cause inconsistent stroke thickness during DPI switches.
- **Study notes:** Keep design parity with 32/64 set.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/closedhandcursor_64.png`
- **Purpose:** 64x64 closed-hand cursor for high DPI.
- **Important data:** PNG 64x64, 8-bit, color type 4.
- **Dependencies:** Same Windows plugin cursor asset path.
- **Integration role:** High-DPI/native large cursor selection.
- **Risks:** Missing/incorrect 64px asset forces upscaling of smaller files.
- **Study notes:** Completes closed-hand size trio (32/48/64).

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/dragcopycursor_32.png`
- **Purpose:** 32x32 drag-copy cursor (drag with copy action feedback).
- **Important data:** Indexed PNG (color type 3) with `PLTE` + `tRNS`.
- **Dependencies:** Palette/transparency handling in PNG decode path.
- **Integration role:** Standard DPI drag-copy feedback icon.
- **Risks:** Palette edits can break anti-aliased edges/transparency ramps.
- **Study notes:** Indexed format suggests tight control over icon colors.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/dragcopycursor_48.png`
- **Purpose:** 48x48 drag-copy cursor.
- **Important data:** Indexed PNG with palette and transparency chunks.
- **Dependencies:** Same drag cursor mapping logic as 32/64.
- **Integration role:** Intermediate DPI cursor variant.
- **Risks:** Inconsistent copy badge positioning across sizes is a UX regression risk.
- **Study notes:** Verify visual centroid matches sibling sizes.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/dragcopycursor_64.png`
- **Purpose:** 64x64 drag-copy cursor.
- **Important data:** Indexed PNG (8-bit palette) with `PLTE`/`tRNS`.
- **Dependencies:** Same Windows drag-action cursor pipeline.
- **Integration role:** High-DPI drag-copy presentation.
- **Risks:** If 64px is absent/corrupt, drag feedback may blur on 200%+ scale.
- **Study notes:** Part of drag-copy size triplet.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/draglinkcursor_32.png`
- **Purpose:** 32x32 drag-link cursor (link action feedback).
- **Important data:** Indexed PNG with explicit palette/transparency.
- **Dependencies:** Action-to-cursor mapping in Windows platform plugin.
- **Integration role:** 1x visual for link drag operation.
- **Risks:** Ambiguous glyph at small size can reduce action clarity.
- **Study notes:** Should remain distinguishable from drag-copy/move variants.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/draglinkcursor_48.png`
- **Purpose:** 48x48 drag-link cursor.
- **Important data:** Indexed PNG (`PLTE`, `tRNS`).
- **Dependencies:** Same decode and selection logic as family.
- **Integration role:** Better fidelity for mid/high DPI.
- **Risks:** Badge/icon proportion drift vs 32/64 can make cursor “jump” visually.
- **Study notes:** Keep hotspot-consistent composition across sizes.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/draglinkcursor_64.png`
- **Purpose:** 64x64 drag-link cursor.
- **Important data:** Indexed PNG with transparency table.
- **Dependencies:** Same Windows drag-link cursor path.
- **Integration role:** High-DPI link-drag indicator.
- **Risks:** Palette simplification at large size can look banded.
- **Study notes:** Verify edge smoothness on transparent background.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/dragmovecursor_32.png`
- **Purpose:** 32x32 drag-move cursor.
- **Important data:** Indexed PNG, palette/transparency based.
- **Dependencies:** Drag action cursor selection (`move`) in plugin code.
- **Integration role:** Standard DPI move feedback cursor.
- **Risks:** Confusion with base pointer if move marker is subtle.
- **Study notes:** Should be visually distinct from copy/link states.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/dragmovecursor_48.png`
- **Purpose:** 48x48 drag-move cursor.
- **Important data:** Indexed PNG (`PLTE` + `tRNS`).
- **Dependencies:** Same family pipeline.
- **Integration role:** Mid/high DPI move cursor.
- **Risks:** Intra-family visual inconsistency affects perceived drag state.
- **Study notes:** Check consistent hotspot with 32/64.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/dragmovecursor_64.png`
- **Purpose:** 64x64 drag-move cursor.
- **Important data:** Indexed PNG with palette/transparency.
- **Dependencies:** Windows platform cursor asset loader.
- **Integration role:** High-DPI move state cursor.
- **Risks:** Corruption/missing file may silently fallback to wrong action cursor.
- **Study notes:** Completes move action size set.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/openhandcursor_32.png`
- **Purpose:** 32x32 open-hand cursor (hover/grabbable state).
- **Important data:** PNG 8-bit, color type 4 (grayscale+alpha).
- **Dependencies:** Hand-cursor state transitions in Qt Windows backend.
- **Integration role:** Default-DPI counterpart to closed-hand set.
- **Risks:** If open/closed styles diverge too much, state transition is unclear.
- **Study notes:** Pair with closedhandcursor_* for interaction semantics.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/openhandcursor_48.png`
- **Purpose:** 48x48 open-hand cursor.
- **Important data:** PNG 48x48, grayscale+alpha.
- **Dependencies:** Same cursor pipeline.
- **Integration role:** Mid/high DPI open-hand rendering.
- **Risks:** Scaling fallback if absent harms cursor crispness.
- **Study notes:** Maintain silhouette parity with 32/64 and closed-hand variants.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/openhandcursor_64.png`
- **Purpose:** 64x64 open-hand cursor.
- **Important data:** PNG 64x64, grayscale+alpha.
- **Dependencies:** Same Windows plugin asset consumption path.
- **Integration role:** High-DPI open-hand state.
- **Risks:** Large-size alpha fringing becomes more noticeable on varied backgrounds.
- **Study notes:** Final member of open-hand DPI set.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/splithcursor_32.png`
- **Purpose:** 32x32 horizontal split-resize cursor.
- **Important data:** 4-bit indexed PNG (color type 3) with minimal palette.
- **Dependencies:** Resize cursor mapping logic (horizontal splitter).
- **Integration role:** Standard DPI splitter handle feedback.
- **Risks:** Very low color depth limits anti-aliasing; can appear jagged.
- **Study notes:** Minimal asset likely optimized for tiny, symbolic cursor.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/splithcursor_48.png`
- **Purpose:** 48x48 horizontal split cursor.
- **Important data:** 4-bit indexed PNG with compact palette/transparency.
- **Dependencies:** Same splitter cursor selection path.
- **Integration role:** Larger DPI variant to avoid scaling blur.
- **Risks:** If visual thickness not adjusted, may look too thin at larger size.
- **Study notes:** Check line weight consistency with 32/64.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/splithcursor_64.png`
- **Purpose:** 64x64 horizontal split cursor.
- **Important data:** 4-bit indexed PNG, small palette.
- **Dependencies:** Horizontal resize cursor mapping in backend.
- **Integration role:** High-DPI splitter cursor.
- **Risks:** Palette-based transparency can cause hard edge halos.
- **Study notes:** Keep center axis and hotspot exact.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/splitvcursor_32.png`
- **Purpose:** 32x32 vertical split-resize cursor.
- **Important data:** 4-bit indexed PNG with `PLTE`/`tRNS`.
- **Dependencies:** Vertical splitter cursor mapping.
- **Integration role:** 1x cursor for vertical resize affordance.
- **Risks:** Easy to confuse with horizontal variant if symmetry is too strong.
- **Study notes:** Validate orientation readability at small size.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/splitvcursor_48.png`
- **Purpose:** 48x48 vertical split cursor.
- **Important data:** Indexed PNG (not grayscale), palette/transparency chunks present.
- **Dependencies:** Same resize cursor infrastructure.
- **Integration role:** Mid/high DPI vertical resize cursor.
- **Risks:** Inconsistent orientation cues across DPI assets can degrade UX.
- **Study notes:** Verify hotspot remains at expected center.

### `sources/desktop/qtbase/src/plugins/platforms/windows/images/splitvcursor_64.png`
- **Purpose:** 64x64 vertical split cursor.
- **Important data:** PNG 8-bit, color type 4 (grayscale+alpha), unlike smaller indexed variants.
- **Dependencies:** Decoder path must handle mixed encodings within one cursor family.
- **Integration role:** High-DPI vertical splitter cursor.
- **Risks:** Mixed encoding (indexed at 32/48 vs GA at 64) can create subtle tone/edge differences.
- **Study notes:** This encoding mismatch is worth a consistency check during visual QA.

