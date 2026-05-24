# Research: sources/base-system/systemd/test/test-journals/corrupted/zstd-truncated-frame.zst

Source group: `group-009132-eca07f017eb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-journals/corrupted/id:000000,sig:06,src:000711,time:110015157,execs:33104794,op:MOpt_havoc,rep:2.zst`

- **Purpose**
  - Corrupted `.zst` test artifact, likely kept as a crash/regression input for journal parsing/decompression paths.
  - `sig:06` in the name strongly suggests this sample once triggered a process abort during fuzzing.

- **Important symbols/configuration**
  - Filename fields (`id`, `sig`, `src`, `time`, `execs`, `op`, `rep`) match AFL/AFL++ style corpus/crash metadata.
  - `.zst` extension and leading bytes are consistent with a Zstandard frame.

- **Dependencies**
  - Consumed by systemd journal test/fuzz harness under `test/test-journals/corrupted`.
  - Exercises zstd handling (`libzstd`) plus journal decode/validation logic.

- **Integration role**
  - Negative test corpus entry to ensure malformed compressed journal data does not crash and is handled safely.

- **Risks**
  - Opaque binary; intent is only inferable from naming.
  - Behavior can vary with parser/decompressor changes; may become brittle across library/version updates if assertions are too strict.

- **Study notes**
  - Track where this exact filename is referenced in test code.
  - Verify expected outcome type (clean error vs abort regression guard).

---

### FILE: `sources/base-system/systemd/test/test-journals/corrupted/id:000000,src:000031,time:210669947,execs:34191940,op:havoc,rep:32.zst`

- **Purpose**
  - Another corrupted zstd sample used to stress error-handling paths in journal-related tests.

- **Important symbols/configuration**
  - AFL-style metadata fields are present (`src`, `time`, `execs`, `op:havoc`, `rep:32`), but no `sig:*` tag in filename.
  - Indicates fuzz-generated mutation lineage even if not explicitly marked as a crash artifact in the name.

- **Dependencies**
  - Same dependency chain: systemd journal test harness + zstd decompression + journal parser/validator layers.

- **Integration role**
  - Broadens malformed-input coverage beyond one crash reproducer; likely targets robustness under high-entropy corruption.

- **Risks**
  - Very large/complex blob can hide multiple failure modes; diagnosing regressions from this file alone is hard.
  - If test expectations are only “fails somehow,” coverage is good but diagnostics are weak.

- **Study notes**
  - Classify expected failure stage (zstd frame parse vs post-decompression journal parse).
  - Pair with sanitizer/fuzz logs if available to recover original bug class.

---

### FILE: `sources/base-system/systemd/test/test-journals/corrupted/zstd-truncated-frame.zst`

- **Purpose**
  - Purpose-built corrupted sample for a **truncated zstd frame** scenario.

- **Important symbols/configuration**
  - Name is explicit (`zstd-truncated-frame`), unlike fuzz-metadata filenames.
  - Header bytes look like zstd data; payload appears intentionally cut off.

- **Dependencies**
  - Directly exercises zstd frame-boundary/error propagation behavior in journal ingestion tests.

- **Integration role**
  - Deterministic regression case for incomplete compressed input, complementing fuzz-generated random corruption.

- **Risks**
  - If truncation handling changes in upstream zstd, exact error codes/messages may differ.
  - Tests should assert semantic behavior (reject safely) rather than overly specific strings/codes.

- **Study notes**
  - Useful anchor case for documenting expected error mapping (I/O truncation vs format corruption).
  - Good candidate for minimal reproducer when auditing parser hardening.

