# Research: sources/multimedia/v4l-utils/utils/edid-decode/test/if/vendor.test

Source group: `group-026310-37e6b1a5da79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/if/audio.test`
- **Purpose**: Binary fixture for an HDMI **Audio InfoFrame** decode test (`if` likely = infoframe).
- **Important symbols/config**: Byte pattern is consistent with InfoFrame header layout (`type/version/length`) plus short payload. This file appears intentionally minimal/zero-padded.
- **Dependencies**: Used by `edid-decode` test logic that can ingest raw InfoFrame bytes.
- **Integration role**: Verifies parser behavior for audio-frame fields and checksum/header handling.
- **Risks**: Opaque binary fixture is hard to review manually; easy to break via encoding/newline corruption.
- **Study notes**: Treat as raw bytes, not text. Confirm expected interpretation against HDMI InfoFrame spec and the corresponding expected-output test.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/if/avi.test`
- **Purpose**: Binary fixture for **AVI (Auxiliary Video Information) InfoFrame** parsing.
- **Important symbols/config**: Structure matches common AVI header pattern (type/version/length) followed by video-related payload bytes.
- **Dependencies**: Consumed by the same InfoFrame decode test path as other `test/if/*` fixtures.
- **Integration role**: Exercises video metadata decode paths (colorspace/aspect/scanning fields, depending on parser coverage).
- **Risks**: Control bytes may be mis-rendered in editors; accidental text-mode edits can invalidate fixture.
- **Study notes**: Cross-check field decode with spec tables to ensure parser output and fixture intent align.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/if/edid.test`
- **Purpose**: Full EDID fixture (base block + extension) for end-to-end EDID parsing tests.
- **Important symbols/config**:
  - Starts with standard EDID header `00 ff ff ff ff ff ff 00`.
  - Contains monitor name descriptor text `SAMSUNG`.
  - Includes CEA extension block (`02 03 ...`) with multiple data blocks and HDMI-related vendor data (`03 0c 00` appears in payload, consistent with HDMI OUI encoding order in EDID bytes).
- **Dependencies**: `edid-decode` EDID parser, CEA/CTA extension decoding logic, vendor block decoders.
- **Integration role**: High-value regression fixture covering mixed capabilities: timings, descriptors, extension parsing, and vendor-specific sections.
- **Risks**: Dense hex blob makes intent hard to maintain; parser changes may silently alter interpretation across many fields.
- **Study notes**: Good candidate for annotated companion docs (key offsets and expected decoded highlights) to reduce maintenance risk.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/if/spd.test`
- **Purpose**: Binary fixture for **Source Product Description (SPD) InfoFrame** decode.
- **Important symbols/config**: Payload includes ASCII vendor/product strings: `Cisco` and `Videocore`.
- **Dependencies**: InfoFrame parser path handling SPD string extraction and formatting.
- **Integration role**: Validates mixed binary+ASCII handling and fixed-length SPD text fields.
- **Risks**: Embedded NUL padding and non-printable bytes can be corrupted by tooling that assumes UTF-8 text.
- **Study notes**: Useful for checking trimming/padding behavior and display of short vs padded strings.

## `sources/multimedia/v4l-utils/utils/edid-decode/test/if/vendor.test`
- **Purpose**: Binary fixture for **Vendor-Specific InfoFrame** parsing.
- **Important symbols/config**: Compact payload likely centered on vendor OUI bytes and minimal vendor payload.
- **Dependencies**: Vendor InfoFrame decode logic and OUI interpretation routines.
- **Integration role**: Ensures vendor-frame dispatch path works separately from standard AVI/audio/SPD frames.
- **Risks**: Very short fixture may not cover edge cases (extended payload variants, malformed lengths, unknown OUIs).
- **Study notes**: Pair with negative/edge fixtures if expanding coverage (bad checksum, unexpected length, unknown vendor).

