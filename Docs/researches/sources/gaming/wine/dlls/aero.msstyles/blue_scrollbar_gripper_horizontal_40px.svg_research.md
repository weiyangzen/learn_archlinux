# Research: sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_gripper_horizontal_40px.svg

Source group: `group-018451-50645df17b0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `blue_scrollbar_gripper_horizontal_25px.bmp`
- **Purpose:** Raster asset for a horizontal scrollbar gripper at a 25 px width variant.
- **Symbols/config:** BMP (Windows V3+/BITMAPV5-style header), `25 x 112`, `32bpp`, pixel data offset `138`.
- **Dependencies/integration:** Paired by stem with `blue_scrollbar_gripper_horizontal_25px.svg`; intended for aero theme resource packing.
- **Risks/study notes:** Binary dump is mostly zero-heavy/opaque blob textually; editing should be done with image tools, not manual patching.

### `blue_scrollbar_gripper_horizontal_25px.svg`
- **Purpose:** Vector-side descriptor for the same 25 px horizontal gripper asset.
- **Symbols/config:** Empty SVG root only; `id="bitmap:25-32"`, `width="25"`, `height="112"`, `viewBox="0 0 6.6145 29.634"`.
- **Dependencies/integration:** Naming and `bitmap:*` id tie it to bitmap export conventions in this theme set.
- **Risks/study notes:** Empty body means no editable vector geometry is preserved here; BMP is the effective visual source.

### `blue_scrollbar_gripper_horizontal_30px.bmp`
- **Purpose:** Horizontal gripper bitmap variant for 30 px sizing.
- **Symbols/config:** BMP, `30 x 135`, `32bpp`, data offset `138`.
- **Dependencies/integration:** Stem-paired with `...30px.svg` and likely selected by UI scaling bucket.
- **Risks/study notes:** Pixel-only artifact; risk of inconsistency if edited without regenerating/aligning paired SVG metadata.

### `blue_scrollbar_gripper_horizontal_30px.svg`
- **Purpose:** Metadata wrapper for 30 px horizontal gripper variant.
- **Symbols/config:** Empty SVG; `id="bitmap:30-32"`, `width="30"`, `height="135"`, `viewBox="0 0 7.9374 35.72"`.
- **Dependencies/integration:** Keeps canonical logical id and dimensions for bitmap mapping.
- **Risks/study notes:** No shapes; source-of-truth appearance is effectively the BMP.

### `blue_scrollbar_gripper_horizontal_40px.bmp`
- **Purpose:** Large horizontal gripper bitmap variant.
- **Symbols/config:** BMP, `40 x 180`, `32bpp`, data offset `138`.
- **Dependencies/integration:** Joins the horizontal size ladder (25/30/40 here) for DPI/theme scaling.
- **Risks/study notes:** Binary-only maintenance; visual drift risk across size ladder if not batch-generated.

### `blue_scrollbar_gripper_horizontal_40px.svg`
- **Purpose:** Vector metadata companion for 40 px horizontal gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:40-32"`, `width="40"`, `height="180"`, `viewBox="0 0 10.583 47.627"`.
- **Dependencies/integration:** Encodes expected bitmap slot identity.
- **Risks/study notes:** Placeholder-like (no geometry); hard to review visual intent from this file alone.

### `blue_scrollbar_gripper_vertical_11px.bmp`
- **Purpose:** Vertical gripper bitmap at 11 px width.
- **Symbols/config:** BMP, `11 x 60`, `32bpp`.
- **Dependencies/integration:** One member of vertical gripper size set for themed scrollbar thumbs.
- **Risks/study notes:** No semantic structure in text form; verify via render checks when changing.

### `blue_scrollbar_gripper_vertical_11px.svg`
- **Purpose:** Metadata SVG for the 11 px vertical gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:11-32"`, `width="11"`, `height="60"`, `viewBox="0 0 2.9104 15.875"`.
- **Dependencies/integration:** ID indicates mapping to 32bpp bitmap resource slot.
- **Risks/study notes:** Empty content; does not document motif/design.

### `blue_scrollbar_gripper_vertical_14px.bmp`
- **Purpose:** Vertical gripper bitmap at 14 px width.
- **Symbols/config:** BMP, `14 x 80`, `32bpp`.
- **Dependencies/integration:** Paired with `...14px.svg`; likely selected at larger DPI.
- **Risks/study notes:** Binary maintenance burden; keep parity with sibling sizes.

### `blue_scrollbar_gripper_vertical_14px.svg`
- **Purpose:** SVG descriptor for 14 px vertical gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:14-32"`, `width="14"`, `height="80"`, `viewBox="0 0 3.7041 21.167"`.
- **Dependencies/integration:** Provides canonical geometry envelope and slot id only.
- **Risks/study notes:** No shapes to diff for visual regressions.

### `blue_scrollbar_gripper_vertical_22px.bmp`
- **Purpose:** Vertical gripper bitmap at 22 px width.
- **Symbols/config:** BMP, `22 x 125`, `32bpp`.
- **Dependencies/integration:** Mid-large vertical variant in scaling set.
- **Risks/study notes:** Text dump indicates largely raw binary; change review should use image diffs.

### `blue_scrollbar_gripper_vertical_22px.svg`
- **Purpose:** Metadata SVG companion for 22 px vertical gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:22-32"`, `width="22"`, `height="125"`, `viewBox="0 0 5.8207 33.073"`.
- **Dependencies/integration:** Maintains naming/size linkage for tooling.
- **Risks/study notes:** Placeholder structure; cannot infer detailed visual from this file.

### `blue_scrollbar_gripper_vertical_27px.bmp`
- **Purpose:** Vertical gripper bitmap at 27 px.
- **Symbols/config:** BMP, `27 x 150`, `32bpp`.
- **Dependencies/integration:** Larger-size bucket for themed scrollbar rendering.
- **Risks/study notes:** Keep synchronized with vector metadata and neighboring sizes to avoid scale discontinuities.

### `blue_scrollbar_gripper_vertical_27px.svg`
- **Purpose:** SVG metadata for 27 px vertical gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:27-32"`, `width="27"`, `height="150"`, `viewBox="0 0 7.1436 39.688"`.
- **Dependencies/integration:** Defines resource id and canvas only.
- **Risks/study notes:** No vector primitives; difficult human audit path.

### `blue_scrollbar_gripper_vertical_36px.bmp`
- **Purpose:** Largest listed vertical gripper bitmap variant.
- **Symbols/config:** BMP, `36 x 200`, `32bpp`.
- **Dependencies/integration:** High-size asset for scale/DPI adaptation.
- **Risks/study notes:** Asset-only file; likely best maintained via scripted export pipeline.

### `blue_scrollbar_gripper_vertical_36px.svg`
- **Purpose:** SVG envelope for 36 px vertical gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:36-32"`, `width="36"`, `height="200"`, `viewBox="0 0 9.5248 52.917"`.
- **Dependencies/integration:** Carries naming/geometry contract with corresponding BMP.
- **Risks/study notes:** No explicit design primitives retained.

### `blue_scrollbar_gripper_vertical_9px.bmp`
- **Purpose:** Smallest listed vertical gripper bitmap variant.
- **Symbols/config:** BMP, `9 x 50`, `32bpp`.
- **Dependencies/integration:** Low-size UI scale target.
- **Risks/study notes:** Small assets are prone to aliasing artifacts if regenerated without pixel-grid discipline.

### `blue_scrollbar_gripper_vertical_9px.svg`
- **Purpose:** Metadata SVG for 9 px vertical gripper.
- **Symbols/config:** Empty SVG; `id="bitmap:9-32"`, `width="9"`, `height="50"`, `viewBox="0 0 2.3812 13.229"`.
- **Dependencies/integration:** Keeps ID and envelope alignment with BMP.
- **Risks/study notes:** No editable geometry; visual intent not represented here.

### `blue_scrollbar_lower_track_horizontal.bmp`
- **Purpose:** Horizontal lower-track strip texture/tile.
- **Symbols/config:** BMP, `1 x 40`, `24bpp` (no alpha channel).
- **Dependencies/integration:** 1-pixel width implies stretch/tile usage for track fill.
- **Risks/study notes:** 24bpp can’t encode per-pixel transparency; blending behavior depends on renderer/composition path.

### `blue_scrollbar_lower_track_horizontal.svg`
- **Purpose:** Vector definition for horizontal lower track.
- **Symbols/config:** `id="bitmap:1-24"`; one `<rect>` with `fill="#f5f5f5"` and `stroke="#0091ea"` plus `stroke-dasharray="0, 2.91042"`.
- **Dependencies/integration:** Encodes color tokens and border style likely exported into 24bpp bitmap.
- **Risks/study notes:** Dashed-stroke rendering can vary slightly across SVG toolchains; export reproducibility should be verified.

### `blue_scrollbar_lower_track_vertical.bmp`
- **Purpose:** Vertical lower-track strip/tile texture.
- **Symbols/config:** BMP, `14 x 5`, `24bpp`.
- **Dependencies/integration:** Companion orientation to horizontal lower track for vertical scrollbar path.
- **Risks/study notes:** Very small raster tile; minor color changes can visibly repeat when tiled.

### `blue_scrollbar_lower_track_vertical.svg`
- **Purpose:** Vector definition for vertical lower track.
- **Symbols/config:** `id="bitmap:14-24"`; one `<rect>` with same palette as horizontal (`#f5f5f5` fill, `#0091ea` stroke, dashed stroke).
- **Dependencies/integration:** Orientation-adjusted companion of horizontal track SVG.
- **Risks/study notes:** Shared style suggests these two should be edited together to avoid orientation mismatch.

### `blue_scrollbar_resizebox_grip_16px.bmp`
- **Purpose:** Resize-box grip bitmap at 16 px scale.
- **Symbols/config:** BMP, `16 x 128`, `32bpp`.
- **Dependencies/integration:** Paired with detailed SVG primitive pattern; used for resize corner grip visuals.
- **Risks/study notes:** If BMP and SVG diverge, future regenerations may overwrite manual raster edits.

### `blue_scrollbar_resizebox_grip_16px.svg`
- **Purpose:** Vector source for 16 px resize-box grip.
- **Symbols/config:** `id="bitmap:16-32"`; 48 `<rect>` dots in `#bdbdbd`, mirrored via `scale(-1,1)`, `scale(1,-1)`, `scale(-1)` around `translate(0 -.26463)`.
- **Dependencies/integration:** Procedural dot pattern supports consistent corner-grip motif across orientations/quadrants.
- **Risks/study notes:** Many repeated primitives; accidental single-rect edits can break symmetry.

### `blue_scrollbar_resizebox_grip_20px.bmp`
- **Purpose:** Resize-box grip bitmap at 20 px scale.
- **Symbols/config:** BMP, `20 x 160`, `32bpp`.
- **Dependencies/integration:** Scale-tier sibling of 16/24/32 variants.
- **Risks/study notes:** Keep motif consistency across sizes; this family appears intended to be proportional variants.

### `blue_scrollbar_resizebox_grip_20px.svg`
- **Purpose:** Vector source for 20 px resize-box grip.
- **Symbols/config:** `id="bitmap:20-32"`; 48 `<rect>` elements, dot size `.79374`, mirrored transforms, `translate(0 -.26463)`.
- **Dependencies/integration:** Same motif topology as 16 px, with larger unit size.
- **Risks/study notes:** Manual numeric edits are error-prone; good candidate for generator-driven maintenance.

### `blue_scrollbar_resizebox_grip_24px.bmp`
- **Purpose:** Resize-box grip bitmap at 24 px scale.
- **Symbols/config:** BMP, `24 x 192`, `32bpp`.
- **Dependencies/integration:** Intermediate-large variant in resize-grip ladder.
- **Risks/study notes:** Raster-only diffs are noisy; rely on SVG source and deterministic export when possible.

### `blue_scrollbar_resizebox_grip_24px.svg`
- **Purpose:** Vector source for 24 px resize grip.
- **Symbols/config:** `id="bitmap:24-32"`; 48 `<rect>` dots under `matrix(1.5 0 0 1.5 -.1323 -.52924)`.
- **Dependencies/integration:** Uses transform scaling instead of redefining all unit sizes; maintains motif geometry with scale factor.
- **Risks/study notes:** Mixed absolute coords + matrix scaling can confuse editors that auto-normalize transforms.

### `blue_scrollbar_resizebox_grip_32px.bmp`
- **Purpose:** Resize-box grip bitmap at 32 px scale.
- **Symbols/config:** BMP, `32 x 256`, `32bpp`.
- **Dependencies/integration:** Largest resize-grip variant in this work item.
- **Risks/study notes:** Higher resolution increases file weight; still strictly asset data with no logic.

### `blue_scrollbar_resizebox_grip_32px.svg`
- **Purpose:** Vector source for 32 px resize grip.
- **Symbols/config:** `id="bitmap:32-32"`; 48 `<rect>` dots under `matrix(2 0 0 2 -1.8779e-5 -.52927)`, mirrored transforms preserve quadrant symmetry.
- **Dependencies/integration:** Scaled continuation of same dot-grid pattern family.
- **Risks/study notes:** Tiny floating-point offsets (`-1.8779e-5`) may be tooling artifacts; normalize carefully to avoid accidental shifts.

