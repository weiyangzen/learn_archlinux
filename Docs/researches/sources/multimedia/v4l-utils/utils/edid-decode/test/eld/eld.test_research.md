# Research: sources/multimedia/v4l-utils/utils/edid-decode/test/eld/eld.test

Source group: `group-026309-ad0ffb7582a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/utils/edid-decode/test/eld/eld.test`

- **Purpose**: Single hex fixture containing one EDID-Like Data (ELD) payload used as an example/test input for ELD parsing (`--eld`) in `edid-decode`.
- **Format in file**: 36 comma-separated bytes (`0x..`) on one line. Parsed as:
  - 4-byte ELD header (outside baseline parser)
  - 32-byte baseline ELD body (`buf[2] = 0x08`, so `8 * 4 = 32`)

- **Important symbols/configuration exercised** (from parser behavior):
  - Header version nibble: `0x10 >> 3 = 2` → Baseline ELD version “861.D or below”.
  - Baseline byte 0 `0x67`: `MNL=7`, CEA EDID version bits map to `861.B/C/D`.
  - Baseline byte 1 `0x36`: ACP/ISRC supported, connection type = DisplayPort, `sad_count=3`.
  - Manufacturer bytes `0x4c,0x2d` decode to `"SAM"`; model bytes `0x01,0x0c` decode to `3073`.
  - Product name bytes decode to `"SAMSUNG"` (7 chars).
  - 3 SAD entries (9 bytes total):
    - `09 07 07` → LPCM, 2ch, 32/44.1/48 kHz, 16/20/24-bit
    - `15 07 50` → AC-3, 6ch, 32/44.1/48 kHz, 640 kb/s
    - `3d 04 c0` → DTS, 6ch, 48 kHz, 1536 kb/s

- **Dependencies**:
  - ELD file ingestion/version/size handling in [`edid-decode.cpp`](/home/sansha/Github/learn_archlinux/sources/multimedia/v4l-utils/utils/edid-decode/edid-decode.cpp)
  - Baseline ELD field parsing in [`parse-eld.cpp`](/home/sansha/Github/learn_archlinux/sources/multimedia/v4l-utils/utils/edid-decode/parse-eld.cpp)
  - Audio/speaker and string/manufacturer decoders in [`parse-cta-block.cpp`](/home/sansha/Github/learn_archlinux/sources/multimedia/v4l-utils/utils/edid-decode/parse-cta-block.cpp) and [`parse-base-block.cpp`](/home/sansha/Github/learn_archlinux/sources/multimedia/v4l-utils/utils/edid-decode/parse-base-block.cpp)

- **Integration role**:
  - Lives in `test/eld` as an ELD example fixture (test README calls out ELD examples in this directory).
  - Useful for validating baseline ELD parse paths, SAD decoding, and manufacturer/product string extraction.

- **Risks / limitations**:
  - No inline expected-output assertions in this file; regression detection depends on external harness/manual diffing.
  - Only one minimal ELD sample; narrow coverage (no malformed/edge ELD cases, no version/overflow negative cases).
  - Port ID is all zeros, so it does not exercise non-zero port-ID formatting paths.

- **Study notes**:
  - This fixture is a good “known-good baseline” for learning parser offsets (`+4` baseline start, `MNL`, `sad_count` arithmetic).
  - To deepen coverage, pair with crafted variants that trigger `Manufacturer name overflow`, `SAD overflow`, unsupported ELD version, and non-ASCII product name warnings.

