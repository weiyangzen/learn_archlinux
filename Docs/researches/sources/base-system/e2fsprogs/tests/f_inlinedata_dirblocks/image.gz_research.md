# Research: sources/base-system/e2fsprogs/tests/f_inlinedata_dirblocks/image.gz

Source group: `group-001727-a2f066f2c58d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedata_dirblocks/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on this fixture image, where corruption is expected and repaired.
- **Important symbols/configuration**:
  - Encodes interactive-fix flow (`Clear? yes`, `Salvage? yes`, `Fix? yes`) consistent with harness defaults (`FSCK_OPT=-yf` in `run_e2fsck`).
  - Asserts first-pass exit status is `1` (`FILE SYSTEM WAS MODIFIED`), not clean.
- **Dependencies**:
  - Compared by `run_e2fsck` against generated first log (`$OUT1`) after `filter.sed` normalization.
  - Depends on deterministic message text from current `e2fsck` behavior.
- **Integration role**:
  - Validates that inline-data directory corruption is detected in pass 2/3 and repaired, including bad `..` inode handling and group directory-count correction.
- **Risks**:
  - Fragile to wording/order changes in fsck diagnostics.
  - Potential platform/version drift if filtered output format changes.
- **Study notes**:
  - Key semantic checkpoints: directory entry corruption in inode `12`, incorrect parent pointer in `/aoo`, metadata fix-up, then modified-FS summary.

### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedata_dirblocks/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass, proving post-repair filesystem consistency.
- **Important symbols/configuration**:
  - All 5 fsck passes complete with no repair prompts/errors.
  - Exit status expected as `0`.
- **Dependencies**:
  - Compared against `$OUT2` from second fsck invocation (`SECOND_FSCK_OPT=-yf` by default).
- **Integration role**:
  - Idempotence check: first pass repairs, second pass clean.
- **Risks**:
  - Can fail on subtle output-text changes even when behavior is correct.
- **Study notes**:
  - Minimal output here is intentional; this file is the “clean-after-fix” contract.

### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedata_dirblocks/image.gz`
- **Purpose**: Compressed ext filesystem fixture containing the specific inline-data directory-block corruption scenario under test.
- **Important symbols/configuration**:
  - Gzip payload, 2,097,152-byte uncompressed image, highly compressible (mostly sparse/zeroed regions).
  - `run_e2fsck` uses it as default `IMAGE`, decompressing to `$TMPFILE`.
- **Dependencies**:
  - `gunzip` in harness (`SKIP_GUNZIP` unset).
  - `e2fsck` binary behavior for inline-data directory parsing/repair.
- **Integration role**:
  - Primary repro artifact driving the two-phase fsck regression.
- **Risks**:
  - Binary fixture is opaque in review; corruption intent must be inferred from expected logs.
  - Regeneration without strict procedure could silently change test semantics.
- **Study notes**:
  - If behavior changes, inspect/regenerate via tests `testnew/testend` workflow rather than editing expect files blindly.

### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedata_dirblocks/name`
- **Purpose**: Human-readable test description shown by the test harness.
- **Important symbols/configuration**:
  - Text: “check inline dir as two dirent blocks”.
- **Dependencies**:
  - Consumed by `test_one`/runner for reporting context.
- **Integration role**:
  - Documents scenario intent succinctly for suite output and triage.
- **Risks**:
  - Low technical risk; only affects readability/discoverability.
- **Study notes**:
  - Confirms this case targets inline-directory encoding across two dirent blocks, matching failures seen in `expect.1`.

