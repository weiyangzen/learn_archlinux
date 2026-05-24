### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-0-0-0.png
Purpose: base offline map tile for timezone selector; Config/symbols: `osm_100-l-1-0-0-0`, PNG 256x256 truecolor (IHDR `8/2`); Dependencies/integration: decoded by Qt image stack and stitched in tile grid; Risks/study: large payload implies detailed content, so corruption would create obvious seam/misalignment.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-1-0-0.png
Purpose: offline tile asset; Config: PNG 256x256 truecolor (`8/2`), coordinate key in filename; Integration: consumed with neighboring tiles by timezoneselector map layer; Risks/study: verify checksum and edge continuity with adjacent `1-1-*` tiles.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-1-0-1.png
Purpose: offline map tile; Config: PNG 256x256 indexed palette (`8/3`, has `PLTE`); Integration: palette tile in same grid set; Risks/study: palette mismatch or wrong gamma could shift land/water tone.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-1-1-0.png
Purpose: offline tile for adjacent cell; Config: indexed PNG 256x256 (`8/3`); Integration: stitched by filename coordinates; Risks/study: compare borders with `...1-1-0-*` and `...1-1-1-1` to avoid visible joins.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-1-1-1.png
Purpose: offline map tile; Config: indexed PNG 256x256 (`8/3`); Integration: part of zoom/layer `osm_100-l-1`; Risks/study: large compressed stream suggests high detail—spot-check decode in runtime.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-0-0.png
Purpose: tile for row/column group `1-2-0-*`; Config: indexed PNG 256x256 (`8/3`); Integration: loaded via static file lookup; Risks/study: ensure no stale tile version versus neighboring set.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-0-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`), 256x256; Integration: same atlas family; Risks/study: check that PLTE ordering is intact (palette corruption breaks rendering globally for this tile).

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-0-2.png
Purpose: sparse/offshore tile likely low-detail; Config: indexed PNG 256x256 (`8/3`) with very short data; Integration: fills low-information grid cell; Risks/study: easy to miss corruption because visually simple—validate hash.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-0-3.png
Purpose: offline tile; Config: indexed PNG 256x256 (`8/3`); Integration: edge neighbor in `1-2-0-*`; Risks/study: inspect runtime antialiasing at boundaries.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-1-0.png
Purpose: offline tile; Config: indexed PNG 256x256 (`8/3`); Integration: map grid composition; Risks/study: moderate/large payload implies meaningful geography—verify against source map snapshot.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-1-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: loaded by coordinate name; Risks/study: palette+IDAT integrity required to avoid hard decode failures.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-1-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`), 256x256; Integration: contributes to same zoom block; Risks/study: this one appears smaller than neighbors—confirm expected sparse content.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-1-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: stitched in row `y=1`; Risks/study: check for seam artifacts with `...1-2-2-*` below.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-2-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map cell in x=2/y=2 cluster; Risks/study: large compressed content warrants decode-time profiling.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-2-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: same layer key `osm_100-l-1`; Risks/study: cross-check neighboring coastlines/roads continuity.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-2-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate-driven static asset; Risks/study: medium payload, validate no truncation in repo storage.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-2-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: edge tile of this local block; Risks/study: if missing, UI will show blank patch.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-3-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: row `y=3` population; Risks/study: keep version consistency with siblings generated from same OSM export run.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-3-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: normal tile decode path; Risks/study: large IDAT may inflate startup I/O if many such tiles are preloaded.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-3-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map atlas piece; Risks/study: compare visual style with nearby tiles for palette coherence.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-2-3-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate endpoint in this 4x4 subsection; Risks/study: ensure no accidental recompression differences causing style drift.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-0.png
Purpose: minimal placeholder tile; Config: 1-bit indexed PNG (`1/3`), 256x256; Integration: likely empty/ocean/mask-like cell; Risks/study: easy to replace accidentally with wrong bit depth.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: normal grid slot; Risks/study: validate with neighboring low-bit placeholders to ensure intentional transitions.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map cell in `x=3,y=0`; Risks/study: high-compression block; check for decode warnings.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: static atlas tile; Risks/study: keep deterministic generation to avoid noisy diffs.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-4.png
Purpose: low-detail tile; Config: 4-bit indexed PNG (`4/3`); Integration: likely reduced-color region; Risks/study: if loader assumes 8-bit palette only, this is a compatibility edge case.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-5.png
Purpose: very sparse tile; Config: 2-bit indexed PNG (`2/3`); Integration: same coordinate indexing; Risks/study: confirm runtime path handles 2-bit indexed PNG reliably.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: grid composition for timezone map background; Risks/study: mixed bit-depth neighborhood increases QA importance.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-0-7.png
Purpose: placeholder/empty tile; Config: 1-bit indexed PNG (`1/3`); Integration: fills extreme low-detail area; Risks/study: maintain exact filename to avoid lookup miss.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: row `1`; Risks/study: check edge continuity with `...3-0-*` and `...3-1-*`.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: atlas element; Risks/study: high payload tile, monitor decompression memory spikes.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate-based retrieval; Risks/study: verify this and neighbors share projection and crop boundaries.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map mesh; Risks/study: potential visual seam if antialias settings differ from adjacent tiles.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-4.png
Purpose: reduced-color tile; Config: 4-bit indexed PNG (`4/3`); Integration: same loader path; Risks/study: ensure image conversion pipeline preserves 4-bit palettes.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-5.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: likely ocean/blank; Risks/study: if replaced by non-blank, map may gain artifact blocks.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: active content cell; Risks/study: validate checksum in CI for binary assets.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-1-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: low-detail fringe area; Risks/study: naming typo would silently break fallback.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: center-region atlas tile; Risks/study: frequent visual reference tile—corruption easy to notice.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate map; Risks/study: large payload, keep LFS/pack settings consistent.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: rendered with sibling tiles; Risks/study: palette drift between generation runs can cause patchy hue differences.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: standard tile decode path; Risks/study: confirm no truncated IDAT chunk after git operations.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: participates in land/water contour continuity; Risks/study: verify neighboring coordinates align.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-5.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: same compositing set; Risks/study: high-complexity content may be sensitive to recompression artifacts.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map cell; Risks/study: check renderer for dithering differences on indexed content.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-2-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: fills sparse grid edge; Risks/study: preserve as tiny binary to avoid repo bloat.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate `...3-3-0`; Risks/study: compare with adjacent rows for seam-free coastlines.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: part of dense block; Risks/study: monitor file integrity on packaging/signing steps.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: atlas unit; Risks/study: confirm this tile is from same style/theme as siblings.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: stitched background; Risks/study: visual QA needed where this meets 4-bit/1-bit neighbors.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: regular grid cell; Risks/study: keep binary diff tracking to catch accidental edits.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-5.png
Purpose: reduced-color tile; Config: 4-bit indexed PNG (`4/3`); Integration: likely simplified area; Risks/study: compatibility check for 4-bit decode across platforms.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: grid composition; Risks/study: mixed-depth neighbors can expose scaling edge bugs.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-3-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: map border coverage; Risks/study: keep exact dimensions 256x256 for tile math.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: row/column in x=3/y=4 region; Risks/study: check neighboring continuity.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: loaded by filename key; Risks/study: detailed payload—validate no partial corruption.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map background segment; Risks/study: confirm style uniformity with adjacent cells.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: same atlas; Risks/study: check seams at all 4 edges.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: composed into offline OSM backdrop; Risks/study: binary assets should be covered by integrity tests.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-5.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse coverage cell; Risks/study: expected near-empty image—avoid false positives in visual diffing.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: standard tile path; Risks/study: validate this tile in runtime due to large compressed block.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-4-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: border/blank zone cell; Risks/study: preserve to keep package size low.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: y=5 series anchor tile; Risks/study: check border joins with `...3-4-*` and `...3-6-*`.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map grid; Risks/study: verify no accidental palette remap.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: stitched by coordinate parsing; Risks/study: medium-size content suggests mostly sparse geography.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map layer piece; Risks/study: check binary integrity and edge continuity.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: static raster tile set; Risks/study: large file size contributes to package weight.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-5.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: neighboring cell in same row; Risks/study: sparse-looking chunks still need hash checks.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: part of continuous map surface; Risks/study: this tile appears compact—likely low-detail region.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-5-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: blank/sparse edge slot; Risks/study: keep exact file to preserve deterministic atlas indexing.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-0.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: row `6`; Risks/study: check decode + visual seam.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: tile-grid renderer; Risks/study: high-detail tile, test render at scale 1x/2x.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-2.png
Purpose: sparse/offshore tile; Config: indexed PNG (`8/3`) with short data; Integration: fills low-feature cell; Risks/study: ensure not mistaken for missing file.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate-based lookup; Risks/study: verify style/tonal consistency.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: part of same map mosaic; Risks/study: corruption here likely obvious due to structured content.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-5.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: standard asset path; Risks/study: compressed payload should be checked for truncation.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map cell; Risks/study: easy to introduce seam if regenerated with different source date.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-6-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse fringe slot; Risks/study: protect against accidental upconversion.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: edge of atlas block; Risks/study: expected near-empty payload.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: row `7`; Risks/study: verify against adjacent placeholder/non-placeholder transitions.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map grid; Risks/study: check for clipped coastlines at right/bottom edges.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-3.png
Purpose: sparse tile; Config: indexed PNG (`8/3`); Integration: lower-detail cell; Risks/study: simple visuals can hide subtle corruption.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: static raster segment; Risks/study: color quantization artifacts acceptable if consistent.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-5.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: coordinate-based atlas lookup; Risks/study: check mismatch risk if one tile regenerated alone.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-6.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: rendered in map panel; Risks/study: run batch decode test to detect latent corruption.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-3-7-7.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: atlas corner slot; Risks/study: preserve tiny file footprint.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: high-index grid area; Risks/study: blank tile expected.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-1.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: neighboring blank/sparse tile; Risks/study: verify not accidentally removed by cleanup tools.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-10.png
Purpose: sparse tile; Config: 2-bit indexed PNG (`2/3`); Integration: same x/y scheme with higher sub-index; Risks/study: 2-bit decode compatibility check.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-11.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: edge slot; Risks/study: ensure filename preserved for deterministic lookup.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-12.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse area coverage; Risks/study: should remain tiny and stable across revisions.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-13.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: non-empty tile in mostly sparse band; Risks/study: good candidate for manual visual check.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-14.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: atlas fringe; Risks/study: maintain exact dimensions and path.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-15.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: fringe cell; Risks/study: avoid accidental binary normalization.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-2.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse region; Risks/study: expected minimal data.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: mixed-density row; Risks/study: seam QA with neighboring 1-bit tiles.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: tile grid renderer; Risks/study: ensure palette not accidentally stripped.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-5.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map backdrop; Risks/study: contains more detail than nearby placeholders, verify styling continuity.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-6.png
Purpose: very low-color tile; Config: 4-bit indexed PNG (`4/3`); Integration: lightweight sparse cell; Risks/study: decoder path for 4-bit PNG should be tested.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-7.png
Purpose: very low-color tile; Config: 4-bit indexed PNG (`4/3`); Integration: adjacent sparse cell; Risks/study: confirm no palette expansion at build-time.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-8.png
Purpose: sparse tile; Config: indexed PNG (`8/3`); Integration: low-feature area; Risks/study: small payload can mask bit-rot unless hash-checked.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-0-9.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: edge index `...0-9`; Risks/study: maintain to avoid missing-cell fallback.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse band `x=4,y=1`; Risks/study: unchanged minimal tile expected.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-1.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: adjacent sparse slot; Risks/study: path/name is key integration symbol.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-10.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: high sub-index in row; Risks/study: expected blank data.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-11.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: map fringe; Risks/study: prevent accidental deletion by “unused assets” scans.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-12.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse coverage; Risks/study: keep checksum stable.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-13.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: isolated non-empty tile in sparse row; Risks/study: important to validate visual correctness manually.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-14.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: fringe slot; Risks/study: minimal payload expected.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-15.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: terminal slot of this subgroup; Risks/study: preserve naming/order.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-2.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse atlas area; Risks/study: low entropy file needs hash-based integrity checks.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: active map cell in sparse row; Risks/study: seam and palette QA.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-4.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map atlas piece; Risks/study: payload appears substantial—test load performance.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-5.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: low-feature cell; Risks/study: verify intended blank.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-6.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse map area; Risks/study: preserve tiny storage form.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-7.png
Purpose: sparse tile with some content; Config: indexed PNG (`8/3`); Integration: coordinate-driven map patch; Risks/study: check transition to neighboring placeholders.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-8.png
Purpose: low-color tile; Config: 4-bit indexed PNG (`4/3`); Integration: lightweight rendering cell; Risks/study: 4-bit decode path coverage needed.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-1-9.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse fringe slot; Risks/study: keep unchanged to avoid grid holes.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: deeper-index sparse area; Risks/study: expected blank.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-1.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: non-empty cell in deep index set; Risks/study: validate against neighboring tile borders.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-10.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: fringe slot; Risks/study: ensure build tooling doesn’t optimize it away.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-11.png
Purpose: sparse-content tile; Config: indexed PNG (`8/3`); Integration: higher sub-index map cell; Risks/study: small payload but non-blank—easy to misclassify.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-12.png
Purpose: sparse-content tile; Config: indexed PNG (`8/3`); Integration: same subgroup; Risks/study: verify no quantization artifacts near any linework.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-13.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: stable binary expected.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-14.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: keep filename exact for indexing math.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-15.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: boundary slot; Risks/study: unchanged tiny payload likely intentional.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-2.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: map cell with content; Risks/study: verify file not truncated (large block).

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-3.png
Purpose: offline tile; Config: indexed PNG (`8/3`); Integration: same deep-index block; Risks/study: perform seam QA with `...10-2` and `...10-4`.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-4.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: expected minimal chunk set.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-5.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: map patch; Risks/study: check runtime interpolation doesn’t blur line features.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-6.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: adjacent map patch; Risks/study: visually compare with nearby tiles for style parity.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-7.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: deep-index grid cell; Risks/study: verify no accidental gamma/ICC differences.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-8.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: same atlas subset; Risks/study: checksum test recommended due to binary nature.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-10-9.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: completes local sequence; Risks/study: can hide bit-rot if not visually prominent.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse region; Risks/study: keep as fixed blank.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-1.png
Purpose: sparse tile with some data; Config: indexed PNG (`8/3`); Integration: row `11`; Risks/study: inspect visual output for tiny features.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-10.png
Purpose: sparse tile; Config: indexed PNG (`8/3`); Integration: high sub-index cell; Risks/study: likely low-detail but non-empty, keep tested.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-11.png
Purpose: sparse tile; Config: indexed PNG (`8/3`); Integration: neighboring cell; Risks/study: payload small—run hash checks.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-12.png
Purpose: sparse tile; Config: indexed PNG (`8/3`); Integration: same series; Risks/study: verify no decode warnings on older Qt image plugins.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-13.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: maintain exact path.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-14.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: expected blank.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-15.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: do not auto-convert bit depth.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-2.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: map patch; Risks/study: border continuity check with `...11-1` and `...11-3`.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-3.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: deep-index map row; Risks/study: large enough to merit visual QA.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-4.png
Purpose: sparse tile; Config: indexed PNG (`8/3`); Integration: neighboring cell; Risks/study: could represent mostly water/desert; verify intended.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-5.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse grid slot; Risks/study: tiny binary, low entropy.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-6.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: regular tile load path; Risks/study: verify against adjacent mixed-depth tiles.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-7.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: same subgroup; Risks/study: ensure no artifacts from aggressive compression.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-8.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: preserve.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-11-9.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: keep deterministic output.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: deep-index sparse band; Risks/study: blank expected.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-1.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: first non-blank in this row; Risks/study: validate seam and palette.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-10.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: keep file present for indexing completeness.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-11.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: higher sub-index cell; Risks/study: small payload—check hash rather than visual only.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-12.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: sibling cell; Risks/study: verify no off-by-one coordinate confusion in loader.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-13.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: do not strip from packages.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-14.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: maintain blank behavior.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-15.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: final slot in subgroup; presence matters.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-2.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: non-empty cell; Risks/study: compare with `...12-1/3` for continuity.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-3.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: map patch; Risks/study: large payload—validate decode in CI.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-4.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: keep bit depth unchanged.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-5.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: low-risk but required for completeness.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-6.png
Purpose: low-color sparse tile; Config: 4-bit indexed PNG (`4/3`); Integration: lightweight map cell; Risks/study: test 4-bit decode path.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-7.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: mixed-density sequence; Risks/study: verify transitions with 1-bit neighbors.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-8.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: same row; Risks/study: ensure style and quantization match nearby cells.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-12-9.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: expected blank output.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-0.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: deep-index fringe row; Risks/study: keep as-is.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-1.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse fringe; Risks/study: unchanged blank expected.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-10.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: high sub-index sparse slot; Risks/study: preserve.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-11.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: non-empty outlier in sparse row; Risks/study: manual visual check recommended.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-12.png
Purpose: sparse/content tile; Config: indexed PNG (`8/3`); Integration: neighboring non-empty cell; Risks/study: verify seam with `...13-11`.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-13.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: required for full grid indexing.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-14.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: sparse slot; Risks/study: should remain unchanged.

### sources/desktop/plasma-workspace/components/timezoneselector/offline_tiles/osm_100-l-1-4-13-15.png
Purpose: placeholder tile; Config: 1-bit indexed PNG (`1/3`); Integration: terminal slot of provided manifest; Risks/study: keep file present to avoid lookup miss at boundary.

**Cross-file study summary**
- Naming is the primary integration symbol: `osm_100-l-1-<x>-<y>-<subtile>`.
- All files are PNG with standard chunk flow (`IHDR`, optional `PLTE`, `IDAT`, `IEND`), mostly 256x256.
- Mixed color depths/types (`8/2`, `8/3`, `4/3`, `2/3`, `1/3`) imply the loader must handle varied indexed formats.
- Main risks are missing/corrupt binaries, palette drift across regenerated subsets, and visible seams at tile edges.
