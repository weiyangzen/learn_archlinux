# Research: sources/multimedia/v4l-utils/utils/edid-decode/test/blockmap-128.test

Source group: `group-026307-172a032b1e75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/256-blocks.test`
- **Purpose:** Stress test for the absolute E-EDID size limit (256 total 128-byte blocks).
- **Important symbols/configuration:** Base block reports `0xff` extension count (byte 126), includes CTA (`0x02...`) and many repeated extension blocks starting with `0x70` (DisplayID tag), each with per-block checksum.
- **Dependencies:** EDID/E-EDID block-counting rules, extension-tag dispatch, checksum validation.
- **Integration role:** Validates `edid-decode` can iterate/parse very large EDIDs without truncation or block-index mistakes.
- **Risks:** Off-by-one at block 255/256 boundary, memory/performance regressions, parser assumptions about mandatory block-map placement.
- **Study notes:** Compare behavior against `blockmap-128.test` and `blockmap-255.test` to isolate block-map logic vs raw large-count handling.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/README`
- **Purpose:** Catalog of test vectors and what parser behavior each one targets.
- **Important symbols/configuration:** Defines categories: input-format parser tests (`quantumdata`, `xorg`, `xrandr`), rare extension/data-block tests, max-size/block-map tests, CTA timing/VFPDB/EEODB cases, legacy EDID versions, standards examples.
- **Dependencies:** Acts as human test manifest for contributors updating `edid-decode` parsing.
- **Integration role:** Prevents accidental removal/misuse of niche regression vectors.
- **Risks:** If this list drifts from actual files, coverage intent becomes unclear.
- **Study notes:** Use this as first pass when adding new decode features to ensure a matching targeted fixture exists.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/blockmap-128.test`
- **Purpose:** Exercise one Block Map extension with a 128-block EDID.
- **Important symbols/configuration:** Base block extension count is `0x7f` (127 extensions + base = 128 total); extension block `0xf0` appears early as Block Map.
- **Dependencies:** Block-map interpretation, high block-index addressing semantics, checksum checks.
- **Integration role:** Regression for parser path where large EDID requires map-based extension tagging.
- **Risks:** Misreading map entries can redirect parser to wrong extension type for later blocks.
- **Study notes:** Useful baseline before testing dual-map (`blockmap-255.test`) behavior.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/blockmap-255.test`
- **Purpose:** Test near-maximum EDID size using two Block Map extensions (255 total blocks).
- **Important symbols/configuration:** Base extension count `0xfe`; contains an initial `0xf0` block map and another `0xf0` map later (second map path).
- **Dependencies:** Multi-segment block-map chaining and parser handling of very high extension indices.
- **Integration role:** Catches regressions in extended block-map traversal and max-size limits below 256.
- **Risks:** Parser may support first map but fail second-map transitions; high chance of silent truncation bugs.
- **Study notes:** Pair with `256-blocks.test` to differentiate “map complexity” failures from “raw count” failures.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/cta-annex-a.test`
- **Purpose:** Fixture derived from CTA standard Annex A example.
- **Important symbols/configuration:** Base EDID + one CTA extension starting `02 01 ...` (older CTA revision layout with descriptor-heavy content).
- **Dependencies:** CTA-861 parsing for legacy revision/block layout.
- **Integration role:** Standards-conformance reference vector.
- **Risks:** Parsers optimized for newer CTA revs can mis-handle older header/data offsets.
- **Study notes:** Good for verifying backward-compatible CTA decode output.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/cta-annex-d.test`
- **Purpose:** Fixture from CTA standard Annex D example.
- **Important symbols/configuration:** CTA block starts `02 03 ...` and includes richer Data Block Collection plus multiple DTDs.
- **Dependencies:** CTA short data-block parsing, DTD extraction in extension space.
- **Integration role:** Cross-check for mainstream CTA-3 style parsing.
- **Risks:** Block collection offset/length errors can corrupt downstream DTD parsing.
- **Study notes:** Compare against Annex A to validate revision-specific parser branches.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/cta-eeodb.test`
- **Purpose:** Test HDMI Forum EDID Extension Override Data Block (EEODB/HF-EEODB) parsing.
- **Important symbols/configuration:** Multi-block EDID with CTA extension containing extended-tag data and an extra extension block (`0x70` tag) following CTA.
- **Dependencies:** CTA extended data-block parsing and HDMI Forum-specific decode paths.
- **Integration role:** Ensures parser recognizes HDMI 2.1-era override signaling, not just classic CTA fields.
- **Risks:** Unknown/extended tags may be dropped or mis-labeled, hiding override behavior.
- **Study notes:** Useful when validating interoperability with block-map/extra-extension handling.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/cta-timings.test`
- **Purpose:** Stress timing parsing across CTA + DisplayID/OVT timing representations.
- **Important symbols/configuration:** Contains block-map-like `0xf0` extension and CTA blocks with dense video/timing-related payloads.
- **Dependencies:** DTD decode, CTA video timing decode, DisplayID timing block decode paths.
- **Integration role:** High-value regression for timing table correctness (mode list, clocks, flags).
- **Risks:** Timing parsers are prone to unit/bitfield mistakes; regressions often subtle.
- **Study notes:** Use when checking changes to timing canonicalization/pretty-print output.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/cta-vesa.test`
- **Purpose:** Validate CTA parsing for VESA-specific CTA data blocks (Display Transfer Characteristics + Video Display Device DB).
- **Important symbols/configuration:** Single CTA extension with vendor/extended data blocks and one DTD.
- **Dependencies:** CTA Data Block Collection including less-common VESA block tags.
- **Integration role:** Covers rare CTA payloads that real displays may omit, preventing parser bit-rot.
- **Risks:** Rare blocks can be treated as unknown and skipped with poor diagnostics.
- **Study notes:** Check that unknown-tag fallback does not swallow known VESA block decoders.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/cta-vfpdb.test`
- **Purpose:** Validate Video Format Preference Data Block (VFPDB) behavior and preferred DTD selection logic.
- **Important symbols/configuration:** Includes hex EDID plus expected decoded text; CTA says VFPDB prefers `DTD 2` while base block has `DTD 1`, and extension also carries `DTD 3`.
- **Dependencies:** CTA VFPDB parser, DTD indexing across blocks, text-output stability.
- **Integration role:** Functional correctness test for “preferred mode” interpretation, not just syntax parsing.
- **Risks:** Drivers/parsers may ignore VFPDB or mis-index DTD numbering across block boundaries.
- **Study notes:** This is the clearest fixture for semantic mode-preference correctness; keep expected text synchronized with parser output changes.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/edid-1.0.test`
- **Purpose:** Legacy EDID v1.0 example.
- **Important symbols/configuration:** Version/revision bytes indicate `1.0`; no extension blocks, descriptor-only base block.
- **Dependencies:** Backward-compatible base EDID parser path.
- **Integration role:** Guards against regressions where parser assumes v1.3+/modern defaults.
- **Risks:** Modern-centric assumptions can break old gamma/timing/descriptor interpretation.
- **Study notes:** Useful sanity check for base-only decode code paths.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/edid-1.1.test`
- **Purpose:** Legacy EDID v1.1 fixture.
- **Important symbols/configuration:** Version bytes indicate `1.1`; classic monitor descriptors and zero extension count.
- **Dependencies:** EDID 1.1-specific compatibility behavior.
- **Integration role:** Ensures continuity across historical EDID revisions.
- **Risks:** Parser may normalize/interpret fields using newer revision rules.
- **Study notes:** Compare with `edid-1.0.test` and `edid-1.2.test` for revision-delta behavior.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/edid-1.2.test`
- **Purpose:** Legacy EDID v1.2 fixture.
- **Important symbols/configuration:** Version bytes indicate `1.2`; includes descriptor patterns not identical to 1.0/1.1 samples.
- **Dependencies:** EDID 1.2 compatibility handling.
- **Integration role:** Completes early-version coverage set listed in README.
- **Risks:** Edge-case descriptor decoding differences across minor revisions may be lost.
- **Study notes:** Run alongside 1.0/1.1 when modifying base-descriptor decode logic.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/ls-ext.test`
- **Purpose:** Test LS-EXT (Localized String Extension) using UTF-8 payload.
- **Important symbols/configuration:** Includes extension tag `0x50` (LS-EXT) with visible UTF-8/ASCII string records (`Fabrikant`, `Model`, `Serienummer`).
- **Dependencies:** LS-EXT parser and localized string table decoding.
- **Integration role:** Regression for multi-language metadata decoding beyond base descriptor text.
- **Risks:** String table offset/length bugs and encoding mis-detection.
- **Study notes:** Good primary fixture for LS-EXT structure and key/value extraction behavior.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/ls-ext16.test`
- **Purpose:** Test LS-EXT with UTF-16BE encoded localized strings.
- **Important symbols/configuration:** Same functional content as `ls-ext.test` but text bytes are UTF-16BE (`00 xx` pattern).
- **Dependencies:** LS-EXT + UTF-16BE decoding path.
- **Integration role:** Ensures encoding-aware LS-EXT parser behavior, not UTF-8-only handling.
- **Risks:** Endianness/termination handling bugs can produce garbled text or truncated fields.
- **Study notes:** Diff output against UTF-8 variant to verify identical semantic strings after decode.

