# Research: sources/desktop/mutter/src/tests/icc-profiles/vx239-calibrated.icc

Source group: `group-011673-17faa30253ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/tests/icc-profiles/sRGB.icc`

**Purpose**
- Canonical generic `sRGB` ICC profile test asset (display class, RGB, PCS XYZ) used as a baseline/reference profile in Mutter color-management tests.

**Important symbols / configuration**
- ICC header markers visible: `mntrRGB XYZ`, `acsp`, creator `APPL`.
- Core colorimetry tags present: `wtpt`, `chad`, `rXYZ`, `gXYZ`, `bXYZ`, `rTRC`, `gTRC`, `bTRC`, `chrm`.
- Metadata/localization tags: `desc`, `cprt`, `meta`, `mluc`, `dict`, `dmdd`.
- Embedded strings indicate:
  - Built via LittleCMS (`lcms`), with `cd-create-profile`/`colord` lineage.
  - License-style text: “free of known copyright restrictions” / `CC0`.
  - Standard-space intent: `STANDARD_spaces` / `srgb`.
- Contains large multilingual `mluc` text blocks (many UTF-16 strings), expected for profile description/copyright fields.

**Dependencies**
- Consumed by ICC/color stack in tests (likely through Mutter + colord/lcms path), but this file itself is pure binary data and has no code dependency declarations.

**Integration role**
- Serves as a stable, widely recognized reference profile for parsing, tag extraction, transforms, and default-profile behavior in tests.

**Risks**
- Binary fixture drift is hard to review in diffs.
- Corrupting tag offsets/lengths breaks parser behavior silently until runtime.
- Multilingual payload increases file size/noise; accidental normalization/encoding rewrites can invalidate the profile.

**Study notes**
- For inspection, use ICC-aware tools (`iccDumpProfile`, `exiftool`, `colormgr` utilities) rather than raw text views.
- Treat as immutable fixture unless test intent explicitly requires profile-data changes.


### `sources/desktop/mutter/src/tests/icc-profiles/vx239-calibrated.icc`

**Purpose**
- Device-specific calibrated monitor ICC profile for ASUS `VX239` (or matching display ID), used to test behavior with real calibrated display data rather than generic sRGB.

**Important symbols / configuration**
- ICC header indicates display profile (`mntrRGB XYZ`).
- Descriptive tags: `desc` (`VX239`), `dscm`, `cprt`, `dmdd`.
- Calibration/measurement-related tags present:
  - `vcgt` (video card gamma table) with large LUT payload.
  - `DevD`, `CIED`, `arts` (device/measurement/vendor metadata blocks).
  - `clrt` primaries (`Red`, `Green`, `Blue`), plus `wtpt`, `bkpt`, `lumi`.
  - Matrix/TRC tags: `rXYZ/gXYZ/bXYZ`, `rTRC/gTRC/bTRC`.
- `dict`/metadata strings show provenance:
  - `DATA_source=calib`, `MEASUREMENT_device=colorhug2`,
  - `MAPPING_device_id=xrandr-...-VX239-...`,
  - `CMF_version=1.4.5`, license `CC0`, product `colord`.

**Dependencies**
- Intended for test paths that exercise calibrated-profile ingestion and LUT/tag handling; relies on ICC parser/transform components in Mutter’s test runtime.

**Integration role**
- Complements generic sRGB fixture by covering real-world calibration metadata and VCGT handling, important for device-profile and compositor color pipeline tests.

**Risks**
- High-complexity binary payload (especially `vcgt`) is fragile to accidental edits.
- Test behavior may vary if code assumes presence/absence of calibration tags.
- Hardware-specific metadata (xrandr device ID) can mislead if interpreted as universally applicable.

**Study notes**
- Validate with structured ICC dump tools before/after any change.
- When debugging test failures, distinguish failures in:
  1. profile parse/tag presence,
  2. calibration LUT application (`vcgt`),
  3. transform math from primaries/TRCs.

