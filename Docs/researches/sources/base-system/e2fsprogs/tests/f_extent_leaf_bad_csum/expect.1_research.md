# Research: sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_csum/expect.1

Source group: `group-001693-f68dcaded36d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_csum/expect.1`

- **Purpose**
  - Golden output for the **first** `e2fsck` pass on this corrupt-image testcase.
  - Encodes expected detection and repair prompt/answer flow for a bad checksum in a leaf extent under `metadata_csum`.

- **Important symbols/configuration**
  - Key diagnostic string: `Inode 12 extent block passes checks, but checksum does not match extent`.
  - Captures concrete extent tuple: logical block `7`, physical block `1090`, length `1`.
  - Includes `Fix? yes`, implying the harness runs fsck with auto-fix behavior (default from `run_e2fsck` is `FSCK_OPT=-yf`).

- **Dependencies**
  - Compared by `run_e2fsck` as `EXP1` against filtered first-run output.
  - Depends on stable message text after `filter.sed` normalization and on `e2fsck` pass ordering.

- **Integration role**
  - Primary regression oracle proving first-run detection + correction of extent-leaf checksum mismatch.
  - Works with `expect.2` to validate “dirty first pass, clean second pass” lifecycle.

- **Risks**
  - Brittle to wording/format changes in `e2fsck` output.
  - If filtering rules change, this fixture may fail without functional regression.

- **Study notes**
  - This is a behavior-level contract: detect checksum mismatch even when extent structure otherwise “passes checks,” then repair successfully with exit status `0`.

---

## FILE: `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_csum/expect.2`

- **Purpose**
  - Golden output for the **second** `e2fsck` run on the same image after first-pass fixes.

- **Important symbols/configuration**
  - No error/fix lines; only clean pass summaries and filesystem usage line.
  - `Exit status is 0` confirms post-repair consistency.

- **Dependencies**
  - Compared as `EXP2` by `run_e2fsck` when `ONE_PASS_ONLY` is not set (default behavior).

- **Integration role**
  - Idempotence check: validates that first-pass repair removes the targeted corruption and does not leave secondary damage.

- **Risks**
  - Same output-fragility as `expect.1`; minor diagnostic text changes can trigger false failures.

- **Study notes**
  - Pairing with `expect.1` is essential: first file tests detection/repair, second tests clean follow-up state.

---

## FILE: `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_csum/image.gz`

- **Purpose**
  - Compressed test fixture containing the intentionally corrupted filesystem image used by this testcase.

- **Important symbols/configuration**
  - Gzip artifact; local metadata shows original uncompressed size `2,097,152` bytes (2 MiB).
  - Consumed as default `IMAGE` by `run_e2fsck` when no override is set.

- **Dependencies**
  - Decompressed by `gunzip < $IMAGE > $TMPFILE` in `run_e2fsck` (unless `SKIP_GUNZIP=true`).
  - Then passed to `e2fsck` with label `-N test_filesys`.

- **Integration role**
  - Ground-truth corrupted input that reproduces the bad leaf-extent checksum scenario.

- **Risks**
  - Binary fixture opacity makes intent hard to audit without reproducer tooling.
  - Potentially sensitive to fsck feature evolution (e.g., checksum handling or extent validation strictness).

- **Study notes**
  - Since there is no per-test `script`, this image must be self-sufficient for the default `f_script` flow.

---

## FILE: `sources/base-system/e2fsprogs/tests/f_extent_leaf_bad_csum/name`

- **Purpose**
  - Human-readable testcase description shown by the test driver.

- **Important symbols/configuration**
  - Text: `bad csum in leaf extent (metadata_csum)`.
  - Encodes focus area (leaf extent checksum) and required feature context (`metadata_csum`).

- **Dependencies**
  - Read by `test_one` as `test_description` when reporting test result status.

- **Integration role**
  - Naming/triage aid in suite output; helps map failures to corruption class quickly.

- **Risks**
  - Low technical risk; stale wording can mislead triage if fixture intent changes.

- **Study notes**
  - Confirms this testcase belongs to the metadata-checksum corruption family and complements similarly named extent tests.

