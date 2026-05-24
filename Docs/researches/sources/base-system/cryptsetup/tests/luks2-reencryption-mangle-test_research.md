# Research: sources/base-system/cryptsetup/tests/luks2-reencryption-mangle-test

Source group: `group-001295-2b037c1d0cf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/tests/luks1-images.tar.xz`
- **Purpose**: Binary test corpus archive for LUKS1-related tests (likely known-good/known-bad header/device images).
- **Important symbols/config**: No in-file symbols (compressed tarball). File type is `tar.xz`; content is opaque in this view.
- **Dependencies**: `xz`/`tar` tooling in test pipelines; downstream scripts that consume unpacked images.
- **Integration role**: Provides reproducible fixtures for compatibility/regression testing without regenerating LUKS1 artifacts at runtime.
- **Risks**: Opaque binary fixture means low reviewability; corruption or stale fixtures can silently invalidate test expectations.
- **Study notes**: Confirm which test scripts unpack/use this archive and whether fixture provenance/checksums are tracked.

## `sources/base-system/cryptsetup/tests/luks2-integrity-test`
- **Purpose**: End-to-end compatibility test for LUKS2 authenticated encryption/integrity modes, including inline integrity tags, detached headers, suspend/resume, and corruption detection.
- **Important symbols/config**:
  - `FAST_PBKDF_OPT` lowers PBKDF cost for test speed.
  - `intformat()` is the core scenario runner: format → dump/status assertions → checksum verification → suspend/resume → close → corruption detection.
  - `dm_integrity_inline_support()` gates inline-tag tests based on `dm-integrity` target version (>=1.12).
  - Fixed expected SHA-256 digests validate deterministic data-path behavior across cipher/integrity combinations.
- **Dependencies**: root privileges, `cryptsetup`, `dmsetup`, `dm-integrity` kernel target, `losetup`, `wipefs`, `sha256sum`, optional `valgrind`.
- **Integration role**: Validates cryptsetup↔kernel dm-crypt/dm-integrity interoperability and metadata/status reporting correctness across many algorithm matrices.
- **Risks**:
  - Fragile assumptions about deterministic checksums across kernel/crypto backend changes.
  - Heavy reliance on external kernel target behavior and exact `dmsetup status` text parsing.
  - Test mutates block devices/mappings; cleanup failures can leave residue.
- **Study notes**: Good map of supported authenticated modes and expected keysize composition (`cipher key + integrity key`).

## `sources/base-system/cryptsetup/tests/luks2-reencryption-mangle-test`
- **Purpose**: Negative/repair-focused test that manually mangles LUKS2 JSON metadata to validate reencryption metadata validation, backward-compat handling, and repair behavior.
- **Important symbols/config**:
  - `img_update_json()` rewrites JSON areas directly and recomputes binary-header SHA-256 checksums at fixed offsets.
  - `img_check_fail*` / `img_check_ok` families encode expected pass/fail and repairability semantics.
  - Tests cover old requirement flags (`online-reencrypt` variants), malformed digests/segments/keyslots, and datashift/decrypt in-progress states.
- **Dependencies**: `cryptsetup`, `jq`, `sha256sum`, `xxd`, `dd`, optional `valgrind`; root only for open/mapper assertions.
- **Integration role**: Regression shield for parser/validator hardening and compatibility migration paths from older reencryption metadata formats.
- **Risks**:
  - Tight coupling to exact on-disk LUKS2 header layout constants (`JSON_MSIZE`, checksum offsets).
  - Breakage risk if metadata layout rules evolve.
  - Some assertions rely on specific repair policy decisions that may intentionally change.
- **Study notes**: High-value file for understanding cryptsetup’s reencryption metadata invariants and what is considered repairable vs fatal.

## `sources/base-system/cryptsetup/tests/luks2-reencryption-test`
- **Purpose**: Comprehensive reencryption functional suite covering offline/online reencrypt/encrypt/decrypt, detached headers, fixed device-size operations, recovery from injected I/O faults, keyslot/token/keyring/volume-key flows, and many edge constraints.
- **Important symbols/config**:
  - Core helpers: `prepare*`, `wipe*`, `check_hash*`, `error_reads/writes/io`, `fix_ios`, and many `*_recover*` scenario functions.
  - `dm_crypt_features()` and `dm_delay_features()` gate sector-size and fault-injection capability.
  - Uses deterministic SHA-1 digests (`HASH1..HASH10`) as behavioral oracles.
  - Covers advanced contexts: keyring tokens, `--volume-key-file`, `--volume-key-keyring`, active-name flows, nested-encryption prevention, sector-size safety checks.
- **Dependencies**: root, kernel modules (`dm-crypt`, `dm-delay`, `scsi_debug`), `dmsetup`, `losetup`, `blkid`, `jq`, `sha256sum`, `xxd`, `keyctl` (when keyring-backed keys are active), optional `valgrind`.
- **Integration role**: Primary integration/regression harness for cryptsetup reencryption state machine and recovery logic against real dm targets.
- **Risks**:
  - Very broad, stateful script: brittle under environment differences and kernel behavior drift.
  - Text parsing and side effects across many mappings increase flake potential.
  - Uses many magic offsets/sizes and implicit assumptions about header geometry.
- **Study notes**: Best single source for reencryption lifecycle semantics and expected CLI behavior under failure/recovery.

## `sources/base-system/cryptsetup/tests/luks2-validation-test`
- **Purpose**: Metadata validation suite for LUKS2 headers using generated malformed/valid image variants, asserting load/repair/reject behavior.
- **Important symbols/config**:
  - `prepare()` unpacks baseline header image and sets fixture workspace.
  - `RUN()` + `test_load()` execute expectation classes:
    - `R`: load succeeds,
    - `F`: load fails (non-crash),
    - `T`: token write path remains safe on non-compact JSON.
  - Generator pipeline (`generators/generate-*.sh`) produces broad malformed variants.
- **Dependencies**: `cryptsetup`, `jq`, `xxd`, `xz`, optional `valgrind`.
- **Integration role**: Guards JSON/schema/range validation and auto-recovery logic for LUKS2 metadata parser/loader.
- **Risks**:
  - Depends on generated fixture correctness; generator regressions can invalidate assertions.
  - Expected outcomes may need updates when validation policy intentionally tightens/loosens.
- **Study notes**: Strong map of parser invariants (JSON shape, object references, size bounds, area overlap, segment/digest/keyslot consistency).

