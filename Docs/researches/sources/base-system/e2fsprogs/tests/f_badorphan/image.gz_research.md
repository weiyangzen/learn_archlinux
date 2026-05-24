# Research: sources/base-system/e2fsprogs/tests/f_badorphan/image.gz

Source group: `group-001618-55384496847e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_badorphan/expect.1`

**Purpose**
- Golden output for the **first `e2fsck` run** against a deliberately corrupted filesystem (bad orphan inode list).
- Verifies that corruption is detected, interactive fixes are applied (`Fix? yes`), metadata is rewritten, and the run exits non-cleanly (`Exit status is 1`) because modifications occurred.

**Important symbols / configuration**
- Repeated repair prompts and accepted answers: `Fix? yes`.
- Orphan-list repair markers: `Inode X was part of the orphaned inode list. FIXED.`
- Full check phases: `Pass 1` through `Pass 5`.
- Post-repair accounting corrections:
  - Block bitmap differences
  - Free blocks/inodes counts
  - Directory count
- Terminal state:
  - `***** FILE SYSTEM WAS MODIFIED *****`
  - `Exit status is 1`
  - Final fs usage line: `59/2048 files ... 1982/8192 blocks`.

**Dependencies**
- Depends on `e2fsck` message format and repair behavior for orphan-list corruption.
- Depends on a specific crafted test image state (from `image.gz`).

**Integration role**
- Acts as strict expected transcript for stage-1 repair in the `f_badorphan` test flow.
- Typically paired with a second run expectation (`expect.2`) to confirm idempotent cleanup.

**Risks**
- Highly brittle to output wording/order changes across `e2fsprogs` versions.
- Any localization, verbosity, or prompt-policy changes can cause false test failures.

**Study notes**
- This file captures both **semantic correctness** (which structures get fixed) and **operator-visible UX** (prompts and status lines).
- The nonzero exit is intentional and signals “fixed corruption,” not runtime failure.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_badorphan/expect.2`

**Purpose**
- Golden output for the **second `e2fsck` run** after repairs from pass 1.
- Validates filesystem is now clean and no fixes are needed.

**Important symbols / configuration**
- Only standard phase lines (`Pass 1`..`Pass 5`), no repair prompts.
- Final state:
  - Same usage summary line as `expect.1`.
  - `Exit status is 0` (clean filesystem).

**Dependencies**
- Assumes prior run already applied all fixes from `expect.1`.
- Depends on consistent phase/status output formatting.

**Integration role**
- Confirms repair convergence/idempotency: first run mutates, second run cleanly verifies.

**Risks**
- Output-format coupling (wording/spacing) can make test fragile.
- If repair behavior changes upstream, this expectation may drift.

**Study notes**
- The `1 -> 0` exit-status transition is the key behavioral invariant across the pair.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_badorphan/image.gz`

**Purpose**
- Compressed binary fixture containing the corrupted filesystem image used by this test scenario.

**Important symbols / configuration**
- Binary gzip payload; no human-readable structure in this view.
- Filename and neighboring expectations imply it encodes a filesystem with a corrupted orphan inode chain.

**Dependencies**
- Requires test harness support to decompress/load raw image.
- Consumed by `e2fsck`-driven test scripts for deterministic corruption reproduction.

**Integration role**
- Source-of-truth test input that triggers the exact repair transcript in `expect.1` and clean transcript in `expect.2`.

**Risks**
- Opaque binary fixture is hard to review/change safely.
- Regeneration drift risk: even small image changes can cascade into many expectation diffs.

**Study notes**
- For deeper analysis, inspect with `gzip -dc`, filesystem tools (`debugfs`, `dumpe2fs`), and test driver scripts; this snippet alone is not enough to map internal inode layout.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_badorphan/name`

**Purpose**
- Human-readable test label: `corrupted orphan list`.

**Important symbols / configuration**
- Single-line descriptor used by test infrastructure/reporting.

**Dependencies**
- Minimal; consumed by harness/UI for naming.

**Integration role**
- Documents scenario intent and improves test-suite readability.

**Risks**
- Low technical risk; only naming/reporting impact if changed.

**Study notes**
- Confirms the scenario focus aligns with orphan-list repair behavior asserted in `expect.1`/`expect.2`.

