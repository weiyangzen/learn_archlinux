# Research: sources/base-system/systemd/src/udev/fido_id/test-fido-id-desc.c

Source group: `group-008874-9339033e7175`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/udev/fido_id/fido_id.c`

- **Purpose**: CLI/udev helper that inspects a HID `report_descriptor` and emits udev properties when the device appears to be a FIDO token.
- **Important symbols/config**:
  - `parse_argv()` handles `--help`/`--version` and optional `SYSFS_PATH`.
  - `run()` resolves device (`sd_device_new_from_syspath` or `device_new_from_strv(environ)`), climbs to HID parent, reads `report_descriptor`, calls `is_fido_security_token_desc()`.
  - On positive detection prints:
    - `ID_FIDO_TOKEN=1`
    - `ID_SECURITY_TOKEN=1`
- **Dependencies**:
  - Linux HID constants (`HID_MAX_DESCRIPTOR_SIZE`).
  - systemd internals: `sd-device`, option/help/logging helpers, udev config/env helpers.
  - Parser contract from `fido_id_desc.h`.
- **Integration role**: Bridge between kernel/sysfs HID metadata and udev rule environment tagging for downstream policy/rule matching.
- **Risks**:
  - Detection is descriptor-based only; spoofed/misdeclared descriptors could be misclassified.
  - Reads only one descriptor blob; unusual descriptor encodings rely on parser robustness.
  - Failure paths mostly log + return, so rule behavior depends on caller handling nonzero statuses.
- **Study notes**:
  - Follow call chain from udev rule invocation into `device_new_from_strv`.
  - Confirm where these env vars are consumed in udev rules/policy (likely FIDO/security-token rules).

## `sources/base-system/systemd/src/udev/fido_id/fido_id_desc.c`

- **Purpose**: Minimal HID report descriptor parser that detects CTAPHID usage (`0xF1D0:0x0001`) and returns match/no-match/error.
- **Important symbols/config**:
  - `FIDO_FULL_USAGE_CTAPHID = 0xf1d00001u`.
  - `is_fido_security_token_desc(const uint8_t *desc, size_t desc_len)`.
  - Handles HID short items and skips long items (`0xFE`) by length.
  - Tracks current usage page (upper 16 bits) and combines with local usage when needed.
  - Return semantics:
    - `1` = FIDO token usage found
    - `0` = parsed, no match
    - `<0` (e.g. `-EINVAL`) = malformed descriptor
- **Dependencies**:
  - `fido_id_desc.h` types/prototype.
  - HID spec encoding assumptions baked into constants and parsing logic.
- **Integration role**: Core classification engine used by runtime tool and fuzz/tests.
- **Risks**:
  - Intentional simplification: not a full HID semantic parser; may miss edge-case descriptors.
  - Long-item skip relies on bounds checks plus loop end condition; malformed lengths end as non-match unless explicit bound error occurs.
  - Strict validity checks (`size > 2` for usage page) can reject unusual but perhaps tolerated descriptors.
- **Study notes**:
  - Verify behavior against HID 1.11 section 6.2.2 corner cases.
  - Good candidate for additional corpus-based fuzz seeds from real-world token descriptors.

## `sources/base-system/systemd/src/udev/fido_id/fido_id_desc.h`

- **Purpose**: Public interface for descriptor classification routine.
- **Important symbols/config**:
  - `int is_fido_security_token_desc(const uint8_t *desc, size_t desc_len);`
- **Dependencies**:
  - `shared-forward.h` for shared type forward declarations/includes.
- **Integration role**: Small boundary used by production code, tests, and fuzz target.
- **Risks**:
  - Contract is implicit (return code meanings documented in `.c`, not enforced in type system).
- **Study notes**:
  - Keep this header minimal to avoid exposing parser internals; current design does that.

## `sources/base-system/systemd/src/udev/fido_id/fuzz-fido-id-desc.c`

- **Purpose**: libFuzzer entrypoint for robustness testing of descriptor parser.
- **Important symbols/config**:
  - `LLVMFuzzerTestOneInput`.
  - `outside_size_range(size, 0, HID_MAX_DESCRIPTOR_SIZE)` gate.
  - Calls `is_fido_security_token_desc` on arbitrary bytes.
- **Dependencies**:
  - Linux HID size cap.
  - systemd fuzz harness helpers (`fuzz_setup_logging`, `outside_size_range`).
- **Integration role**: Continuous security/robustness validation against malformed input.
- **Risks**:
  - Only tests parser function, not file I/O/device plumbing from `fido_id.c`.
- **Study notes**:
  - Extend with seed corpus from `test-fido-id-desc.c` plus real descriptors for coverage guidance.

## `sources/base-system/systemd/src/udev/fido_id/test-fido-id-desc.c`

- **Purpose**: Unit tests for positive, negative, and malformed descriptor handling.
- **Important symbols/config**:
  - Test groups:
    - `__fido`: descriptors expected to match.
    - `__non_fido`: wrong page/usage/irrelevant HID descriptors expected to return `0`.
    - `__invalid`: truncation/format errors expected `<0`.
  - `DEFINE_TEST_MAIN(LOG_INFO)` test runner integration.
- **Dependencies**:
  - systemd test framework (`tests.h`, `TEST`, `assert_se`).
  - Parser API from `fido_id_desc.h`.
- **Integration role**: Encodes parser contract and regression protection for known cases.
- **Risks**:
  - Coverage is focused and hand-crafted; may miss multi-collection/complex descriptor layouts.
  - Assertions check return class but not detailed error-code specificity.
- **Study notes**:
  - Useful as canonical examples of descriptor bytes and expected outcomes.
  - Pair with fuzzing for broader malformed-input surface.

