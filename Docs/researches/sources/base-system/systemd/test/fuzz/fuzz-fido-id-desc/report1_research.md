# Research: sources/base-system/systemd/test/fuzz/fuzz-fido-id-desc/report1

Source group: `group-008917-45de6f296c9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-fido-id-desc/crash0`

- **Purpose**: Minimal regression-style fuzz input for `src/udev/fido_id/fuzz-fido-id-desc.c` targeting `is_fido_security_token_desc()`.
- **Important symbols/config**:
  - Consumed by `LLVMFuzzerTestOneInput()`.
  - Input passes fuzz guard `outside_size_range(size, 0, HID_MAX_DESCRIPTOR_SIZE)` (size is 6).
  - Parser of interest: `is_fido_security_token_desc(const uint8_t *desc, size_t desc_len)`.
- **Behavioral shape**:
  - Bytes: `0f 0f 0f 0f cc 0f`.
  - Exercises short-item decoding and then an out-of-bounds size condition on final item, leading to parser error path (`-EINVAL`).
- **Dependencies**: Fuzz harness (`fuzz.h`), Linux HID constant (`<linux/hid.h>`), parser implementation (`fido_id_desc.c`).
- **Integration role**: Keeps malformed-descriptor boundary handling covered in fuzz corpus.
- **Risks/study notes**:
  - High value is memory-safety regression detection around `pos + size > desc_len`.
  - Name suggests prior crash provenance; current parser logic appears to classify as invalid descriptor path.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-fido-id-desc/crash1`

- **Purpose**: Another tiny malformed-input corpus entry for the same fuzz target/parser.
- **Important symbols/config**:
  - Same harness path and size gating as above.
  - Hits mixed short-item decoding patterns (including zero-size/4-byte encodings).
- **Behavioral shape**:
  - Bytes: `f8 fb f8 fb fb dc`.
  - Stresses unusual tag/type combinations and size-code handling in descriptor walk loop.
- **Dependencies**: Same as `crash0` (`fuzz-fido-id-desc.c` + `fido_id_desc.c`).
- **Integration role**: Broadens malformed-byte coverage for parser robustness.
- **Risks/study notes**:
  - Useful for guarding against arithmetic/loop bugs in item stepping logic.
  - Not semantically meaningful HID content; value is defensive parsing coverage.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-fido-id-desc/report0`

- **Purpose**: Structured seed input representing a valid HID descriptor that is **non-FIDO**.
- **Important symbols/config**:
  - Byte sequence matches the `NON_FIDO_HID_DESC_3` fixture in `src/udev/fido_id/test-fido-id-desc.c`.
  - Expected parser outcome: `0` (valid descriptor, not CTAP HID usage).
- **Behavioral shape**:
  - 71-byte keyboard-style report descriptor (usage page `0x01` etc.), no `FIDO_FULL_USAGE_CTAPHID` (`0xF1D00001`).
- **Dependencies**: Parser constants/logic in `fido_id_desc.c` (usage-page + usage composition).
- **Integration role**: Seed corpus for negative classification quality (reduce false positives).
- **Risks/study notes**:
  - Important for correctness, not just safety: ensures parser doesn’t over-classify generic HID as FIDO.
  - Good paired study with `report1` to understand positive vs negative matching behavior.

## FILE: `sources/base-system/systemd/test/fuzz/fuzz-fido-id-desc/report1`

- **Purpose**: Structured seed input representing a canonical **FIDO CTAP HID** descriptor.
- **Important symbols/config**:
  - Byte sequence matches `FIDO_HID_DESC_1` fixture in `src/udev/fido_id/test-fido-id-desc.c`.
  - Expected parser outcome: positive (`> 0`) once usage resolves to `FIDO_FULL_USAGE_CTAPHID`.
- **Behavioral shape**:
  - 34-byte descriptor containing usage page `0xF1D0` and usage `0x01`, forming full usage `0xF1D00001`.
- **Dependencies**: `is_fido_security_token_desc()` usage tracking rules (global usage page + local usage).
- **Integration role**: Positive seed in fuzz corpus; validates that fuzzing retains known-good FIDO recognition path.
- **Risks/study notes**:
  - Helps catch regressions that would break actual token identification (`ID_FIDO_TOKEN=1` path in `fido_id.c`).
  - Critical semantic counterpart to non-FIDO and malformed corpus entries.

