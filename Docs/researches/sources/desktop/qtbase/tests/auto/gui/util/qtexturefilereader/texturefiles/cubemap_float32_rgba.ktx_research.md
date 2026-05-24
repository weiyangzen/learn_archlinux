# Research: sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/cubemap_float32_rgba.ktx

Source group: `group-016315-ad7dd1670d7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/car.ktx`
- **Purpose:** Baseline KTX v1 fixture for single-level, single-face compressed texture parsing.
- **Important symbols/config:** Header shows KTX magic, little-endian marker `0x01020304`, size `146x80`; test expects `glFormat=0`, `glInternalFormat=0x9278` (ETC2/EAC RGBA), `glBaseInternalFormat=0x1908`, `levels=1`, `faces=1`, data offset `68`, length `11840`.
- **Dependencies:** Consumed by `QTextureFileReader` KTX handler via Qt test resource system.
- **Integration role:** Used by `checkHandlers_data()`/`checkHandlers()` to validate core KTX compressed-path decoding.
- **Risks:** Any binary re-encode can shift payload offset/length and break strict comparisons.
- **Study notes:** Good reference for “minimal valid compressed KTX” expectations.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/car_mips.ktx`
- **Purpose:** KTX v1 fixture validating mip-chain parsing.
- **Important symbols/config:** `146x80`, `glInternalFormat=0x9274` (ETC2 RGB8), `glBaseInternalFormat=0x1907`, `levels=8`, `faces=1`; expected per-level offsets/lengths are asserted exactly in test.
- **Dependencies:** Same KTX reader path as `car.ktx`.
- **Integration role:** Verifies multi-level bookkeeping (`numLevels`, `dataOffset(i)`, `dataLength(i)`).
- **Risks:** Offset table is brittle; tiny header/data changes invalidate many assertions.
- **Study notes:** Primary fixture for debugging mip packing/alignment regressions.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/cubemap_float32_rgba.ktx`
- **Purpose:** Uncompressed float RGBA cubemap fixture with mipmaps.
- **Important symbols/config:** `16x16`, `glType=0x1406` (`GL_FLOAT`), `glTypeSize=4`, `glFormat=0x1908`, `glInternalFormat=0x8814` (`RGBA32F`), `faces=6`, `levels=5`; contains KTX key/value `KTXorientation=S=r,T=d`.
- **Dependencies:** KTX parser plus cubemap/face-aware layout handling in `QTextureFileData`.
- **Integration role:** Exercises non-compressed path, cubemap face count, and mip-level offsets/lengths.
- **Risks:** Cubemap+float combination is high-surface-area for parser bugs (face stride, level stride).
- **Study notes:** Best fixture for validating advanced KTX layout logic.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/cubemap_metadata.ktx`
- **Purpose:** KTX metadata parsing fixture.
- **Important symbols/config:** `10x10`, cubemap (`faces=6`), one mip level; key/value area includes `test A`, `test B`, `test C` with padded values (`"1\0""00"` etc. in assertions).
- **Dependencies:** `QTextureFileData::keyValueMetadata()` behavior and KTX key/value padding handling.
- **Integration role:** Used only by `checkMetadata()` to verify metadata map extraction.
- **Risks:** Padding/null handling is format-sensitive; metadata normalization changes can break this test.
- **Study notes:** Useful for checking exact byte-preserving metadata semantics, not just key presence.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/invalid.ktx`
- **Purpose:** Negative fixture for robustness (invalid/truncated KTX).
- **Important symbols/config:** Header advertises ETC2-like texture but file is extremely short/truncated after minimal fields.
- **Dependencies:** Error-handling path in KTX reader.
- **Integration role:** `checkInvalid()` ensures parser does not crash and returns empty metadata.
- **Risks:** If validation behavior tightens/loosens, this can silently move from “invalid-but-safe” to different failure mode.
- **Study notes:** Guardrail for crash safety rather than semantic correctness.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/newlogo.astc`
- **Purpose:** ASTC fixture for linear-color internal format handling.
- **Important symbols/config:** ASTC magic `0x5CA1AB13`, block size `10x6`, dimensions `111x78x1`; expected `glInternalFormat=0x93B9`, `levels=1`, data offset `16`, length `2496`.
- **Dependencies:** ASTC handler in `QTextureFileReader`.
- **Integration role:** Validates ASTC header decode and data sizing.
- **Risks:** Changing ASTC encoder/settings can alter payload size/content and break expected length.
- **Study notes:** Pair with sRGB variant to isolate format-ID differences.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/newlogo_srgb.astc`
- **Purpose:** ASTC sRGB counterpart to `newlogo.astc`.
- **Important symbols/config:** Same block geometry and dimensions (`10x6`, `111x78x1`) and same payload length (`2496`), but expected `glInternalFormat=0x93D9` (sRGB variant).
- **Dependencies:** ASTC handler format mapping (linear vs sRGB).
- **Integration role:** Regression check that reader distinguishes ASTC color space correctly.
- **Risks:** Easy to regress by mapping all ASTC to one internal format.
- **Study notes:** Minimal-diff fixture to test only internal-format classification.

### `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/texturefiles/pattern.pkm`
- **Purpose:** PKM/ETC fixture for non-KTX compressed texture path.
- **Important symbols/config:** PKM signature `PKM 10`, encoded/original size `64x64`; expected `glFormat=0`, `glInternalFormat=0x8D64` (ETC1), `levels=1`, `faces=1`, data offset `16`, length `2048`.
- **Dependencies:** PKM reader path in `QTextureFileReader`.
- **Integration role:** Confirms PKM parsing works alongside KTX/ASTC in shared API.
- **Risks:** `file` utility reports generic `data`; parser assumptions are mostly validated only through this test.
- **Study notes:** Baseline for ETC1 legacy format compatibility in Qt texture loading tests.

