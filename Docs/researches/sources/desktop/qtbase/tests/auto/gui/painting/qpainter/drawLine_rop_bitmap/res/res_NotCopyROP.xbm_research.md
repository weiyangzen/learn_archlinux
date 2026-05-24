# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/drawLine_rop_bitmap/res/res_NotCopyROP.xbm

Source group: `group-016242-8edc7eede57b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `res_AndNotROP.xbm`
- **Purpose:** Golden 1-bit expected output for `QPainter` line drawing with `AndNotROP` raster operation in `drawLine_rop_bitmap` tests.
- **Key symbols/config:** `res_AndNotROP_width 8`, `res_AndNotROP_height 8`, `res_AndNotROP_bits[]` (XBM payload).
- **Dependencies:** XBM parsing in Qt image/bitmap loading path; test harness data loading from `tests/auto/gui/painting/qpainter`.
- **Integration role:** Compared against runtime-rendered bitmap result for the corresponding ROP mode.
- **Risks/study notes:** 8x8 1bpp nominally needs 8 bytes, but array contains extra trailing bytes; test behavior depends on loader tolerance and historical fixture stability.

## `res_AndROP.xbm`
- **Purpose:** Expected bitmap fixture for `AndROP` mode.
- **Key symbols/config:** `res_AndROP_width/height` and `res_AndROP_bits[]`.
- **Dependencies:** Same Qt XBM decode + qPainter autotest data plumbing.
- **Integration role:** Golden reference for one raster-op branch in `drawLine_rop_bitmap`.
- **Risks/study notes:** Contains non-minimal byte payload beyond core bitmap data; avoid “cleanup” edits unless test expectations are revalidated.

## `res_ClearROP.xbm`
- **Purpose:** Golden output for `ClearROP` (clear destination logic path).
- **Key symbols/config:** `res_ClearROP_width/height`, `res_ClearROP_bits[]`.
- **Dependencies:** Qt bitmap/XBM reader and test comparison utilities.
- **Integration role:** Verifies clear-style ROP behavior on monochrome bitmap line draws.
- **Risks/study notes:** Extra trailing bytes present; fixture likely preserved verbatim from generator era.

## `res_CopyROP.xbm`
- **Purpose:** Expected output for `CopyROP`.
- **Key symbols/config:** `res_CopyROP_width/height`, `res_CopyROP_bits[]`.
- **Dependencies:** Same test data loading and ROP execution path.
- **Integration role:** Baseline “copy source into destination” mode validation.
- **Risks/study notes:** Payload includes distinct tail pattern (not just `0xff` fill), reinforcing that files should be treated as binary-golden artifacts, not hand-normalized.

## `res_NandROP.xbm`
- **Purpose:** Golden output for `NandROP`.
- **Key symbols/config:** `res_NandROP_width/height`, `res_NandROP_bits[]`.
- **Dependencies:** Qt ROP logic + XBM fixture parser.
- **Integration role:** Checks NAND compositing outcome for line rendering.
- **Risks/study notes:** Tail bytes include printable-looking values; likely irrelevant to pixel core but sensitive to fixture byte-for-byte conventions.

## `res_NopROP.xbm`
- **Purpose:** Expected bitmap for `NopROP` (destination unchanged semantics).
- **Key symbols/config:** `res_NopROP_width/height`, `res_NopROP_bits[]`.
- **Dependencies:** Same autotest and bitmap loader pipeline.
- **Integration role:** Confirms no-op behavior in raster-op switch.
- **Risks/study notes:** Still ships with extended byte array; changing formatting/serialization can cause false diffs in legacy tests.

## `res_NorROP.xbm`
- **Purpose:** Golden output for `NorROP`.
- **Key symbols/config:** `res_NorROP_width/height`, `res_NorROP_bits[]`.
- **Dependencies:** Qt painting backend and monochrome image loading.
- **Integration role:** Validates NOR branch correctness.
- **Risks/study notes:** Same oversized payload pattern as other inverse-style ROP fixtures.

## `res_NotAndROP.xbm`
- **Purpose:** Expected output for `NotAndROP`.
- **Key symbols/config:** `res_NotAndROP_width/height`, `res_NotAndROP_bits[]`.
- **Dependencies:** Test runner’s resource loading and QPainter ROP implementation.
- **Integration role:** Covers inverted-AND logic path.
- **Risks/study notes:** Fixture should be regenerated only via project tooling (`utils/createImages`) to avoid accidental semantic drift.

## `res_NotCopyROP.xbm`
- **Purpose:** Golden output for `NotCopyROP`.
- **Key symbols/config:** `res_NotCopyROP_width/height`, `res_NotCopyROP_bits[]`.
- **Dependencies:** Qt XBM decode + raster-op execution.
- **Integration role:** Checks bitwise NOT-copy behavior for line draw.
- **Risks/study notes:** Nontrivial extra bytes indicate legacy serializer fingerprints; manual edits are high risk.

## `res_NotOrROP.xbm`
- **Purpose:** Expected bitmap fixture for `NotOrROP`.
- **Key symbols/config:** `res_NotOrROP_width/height`, `res_NotOrROP_bits[]`.
- **Dependencies:** Same qPainter autotest data path.
- **Integration role:** Verifies inverted-OR ROP result.
- **Risks/study notes:** Extra tail bytes likely ignored for pixels but may matter for fixture consistency policies.

## `res_NotROP.xbm`
- **Purpose:** Golden output for unary `NotROP`.
- **Key symbols/config:** `res_NotROP_width/height`, `res_NotROP_bits[]`.
- **Dependencies:** Qt bitmap loader and painter ROP handling.
- **Integration role:** Ensures destination inversion behavior is correct in bitmap target mode.
- **Risks/study notes:** Extended payload pattern repeats across several files; indicates shared generation artifact, not isolated corruption.

## `res_NotXorROP.xbm`
- **Purpose:** Expected result for `NotXorROP`.
- **Key symbols/config:** `res_NotXorROP_width/height`, `res_NotXorROP_bits[]`.
- **Dependencies:** Same as sibling fixtures.
- **Integration role:** Covers inverted-XOR composition path in regression suite.
- **Risks/study notes:** Treat as immutable golden unless full fixture regeneration and cross-platform test verification are performed.

## `res_OrNotROP.xbm`
- **Purpose:** Golden output for `OrNotROP`.
- **Key symbols/config:** `res_OrNotROP_width/height`, `res_OrNotROP_bits[]`.
- **Dependencies:** XBM parser + qPainter ROP logic.
- **Integration role:** Validates OR-with-inverted-source/destination variant (per Qt ROP semantics).
- **Risks/study notes:** Tail data includes non-pixel-looking bytes; avoid assumptions that array length equals image payload length.

## `res_OrROP.xbm`
- **Purpose:** Expected bitmap for `OrROP`.
- **Key symbols/config:** `res_OrROP_width/height`, `res_OrROP_bits[]`.
- **Dependencies:** Qt testdata ingestion and paint engine behavior.
- **Integration role:** Confirms OR composition for line draw on monochrome bitmap.
- **Risks/study notes:** Shares legacy trailing-byte signature seen in several “all-`0xff` tail” fixtures.

## `res_SetROP.xbm`
- **Purpose:** Golden output for `SetROP` (force-set bits behavior).
- **Key symbols/config:** `res_SetROP_width/height`, `res_SetROP_bits[]`.
- **Dependencies:** Same loader/comparison stack.
- **Integration role:** Ensures set operation branch is stable across paint engines/backends.
- **Risks/study notes:** Contains oversized payload; fixture mutation by external XBM tools may silently alter test meaning.

## `res_XorROP.xbm`
- **Purpose:** Expected output for `XorROP`.
- **Key symbols/config:** `res_XorROP_width/height`, `res_XorROP_bits[]`.
- **Dependencies:** Qt monochrome draw path, raster-op implementation, test harness data loading.
- **Integration role:** Core XOR regression oracle in `drawLine_rop_bitmap`.
- **Risks/study notes:** As with peers, payload exceeds minimal 8x8 data size; preserve exact file bytes unless intentionally regenerating all related ROP fixtures.

