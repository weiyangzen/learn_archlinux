# Research: sources/base-system/e2fsprogs/tests/f_ea_inode_no_feature/expect.1

Source group: `group-001672-8b60244179a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_no_feature/expect.1`

**Purpose**
- Golden output for the **first fsck run** on a crafted image where an inode references an EA inode but the filesystem superblock lacks the `EA_INODE` feature flag.

**Important symbols / configuration**
- Key diagnostic: `Inode 12 references EA inode but superblock is missing EA_INODE feature`.
- Interactive repair expectation: `Fix? yes`.
- Expected mutation marker: `***** FILE SYSTEM WAS MODIFIED *****`.
- Expected non-clean exit: `Exit status is 1`.

**Dependencies**
- Depends on `e2fsck` pass ordering/output format (Pass 1..5 text).
- Depends on test harness behavior that auto-answers prompts (accepting fix).

**Integration role**
- Verifies detection + repair path for feature/inode inconsistency.
- Establishes that first run is corrective and non-zero due to modifications.

**Risks**
- Brittle against output wording/format changes across e2fsprogs versions.
- Hard-coded inode/block counts (`13/128`, `63/1024`) may fail if fixture generation changes.
- Assumes prompt text and default answer flow remain stable.

**Study notes**
- This is a classic two-phase fsck regression pattern: run 1 fixes and reports changes.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_no_feature/expect.2`

**Purpose**
- Golden output for the **second fsck run** after repairs from `expect.1`.

**Important symbols / configuration**
- No error/fix prompt expected.
- Clean completion with `Exit status is 0`.
- Same pass progression and final usage summary retained.

**Dependencies**
- Depends on repaired state produced by first run.
- Depends on deterministic fs metadata after fix.

**Integration role**
- Confirms idempotence: once repaired, rerun is clean and exits success.
- Paired with `expect.1` to validate full detect→repair→clean lifecycle.

**Risks**
- Sensitive to minor output changes or metadata count drift.
- If prior step does not apply fix exactly, this expectation fails downstream.

**Study notes**
- Together with `expect.1`, this encodes regression protection against repeated false positives.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_no_feature/image.gz`

**Purpose**
- Compressed filesystem fixture used as test input for the EA-inode/feature-mismatch scenario.

**Important symbols / configuration**
- Binary gzip payload; internal filesystem structure is not directly visible from provided chunk.
- Likely contains the crafted inode/superblock inconsistency referenced by expectations.

**Dependencies**
- Consumed by test harness tooling that decompresses/feeds image to `e2fsck`.
- Coupled to expected inode/block accounting in `expect.1` and `expect.2`.

**Integration role**
- Ground-truth artifact that triggers the targeted checker path.
- Core reproducibility anchor for this regression case.

**Risks**
- Opaque binary: hard to review diffs and intent without regeneration scripts.
- Potential fixture corruption or accidental regeneration can break expected counts/output.
- Compression/container changes can obscure whether semantic fs content changed.

**Study notes**
- For deeper analysis, inspect via `gzip -dc` + ext image tooling (`debugfs`, `dumpe2fs`, `e2fsck -fn`) in a controlled environment.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_ea_inode_no_feature/name`

**Purpose**
- Human-readable test descriptor: `inode with ea inode but EA_INODE feature is not set`.

**Important symbols / configuration**
- Encodes the exact scenario in plain language; likely used by test listing/reporting.

**Dependencies**
- Depends on harness conventions for `name` files in test directories.

**Integration role**
- Improves discoverability and reporting clarity for this regression test.

**Risks**
- Minimal technical risk; only drift risk is description not matching fixture semantics.

**Study notes**
- Useful anchor when mapping failures in CI logs back to test intent.

