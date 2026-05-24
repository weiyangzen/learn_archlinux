# Research: sources/base-system/e2fsprogs/tests/f_dupdot/image.gz

Source group: `group-001663-c2912114ac78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_dupdot/expect.1`

**Purpose**
- Golden output for the **first** `e2fsck` run on a corrupted filesystem image containing duplicate `.` / `..` directory entries.
- Captures an interactive repair path where all fixes are answered `yes`.

**Important symbols / configuration**
- Fsck phase markers: `Pass 1` … `Pass 5`.
- Key diagnostics:
  - `Entry '.' ... is duplicate '.' entry.`
  - `Entry '..' ... is duplicate '..' entry.`
  - `Unattached inode 13` → connect to `/lost+found`.
  - `Inode 13 ref count is 2, should be 1.`
  - `Unattached zero-length inode 14. Clear? yes`
- Expected state markers:
  - `***** FILE SYSTEM WAS MODIFIED *****`
  - `Exit status is 1` (non-clean, modified filesystem).

**Dependencies**
- Depends on `e2fsck` message text stability and pass ordering.
- Depends on the specific corruption layout in `image.gz`.

**Integration role**
- Acts as the baseline assertion for “repair-needed” run behavior in `f_dupdot`.
- Paired with `expect.2` to validate post-repair clean run.

**Risks**
- Brittle against wording/format changes in `e2fsck` output.
- Locale/output-format differences could break matching if test harness is strict.

**Study notes**
- This fixture demonstrates not just detection, but expected remediation sequence and resulting exit code semantics.

---

## `sources/base-system/e2fsprogs/tests/f_dupdot/expect.2`

**Purpose**
- Golden output for the **second** `e2fsck` run after repairs from `expect.1`.
- Validates filesystem consistency after fixes.

**Important symbols / configuration**
- Same pass progression (`Pass 1`…`Pass 5`) with no repair prompts.
- Final line: `Exit status is 0` (clean filesystem).

**Dependencies**
- Depends on successful first-pass repairs against the same image.
- Depends on stable output for clean-check runs.

**Integration role**
- Confirms idempotence/cleanup: once fixed, recheck should be clean and non-interactive.

**Risks**
- Same output-string brittleness as `expect.1`.
- Any behavioral change in post-repair inode/block accounting could require fixture updates.

**Study notes**
- Together with `expect.1`, this forms a two-step regression test: “detect+fix” then “verify clean”.

---

## `sources/base-system/e2fsprogs/tests/f_dupdot/image.gz`

**Purpose**
- Compressed filesystem test image used to trigger duplicate `.`/`..` corruption scenario.

**Important symbols / configuration**
- Binary gzip payload; content not human-readable in provided chunk.
- Filename strongly indicates canonical fixture image for this test case.

**Dependencies**
- Consumed by test harness and `e2fsck` during `f_dupdot` execution.
- Coupled to expected outputs in `expect.1` and `expect.2`.

**Integration role**
- Provides deterministic corrupted input state required to exercise directory-entry repair logic.

**Risks**
- Opaque binary fixture is hard to audit manually.
- If regenerated with different filesystem metadata, expected outputs/exit codes may drift.

**Study notes**
- For deeper analysis, decompress and inspect with filesystem tools in a separate step; this chunk alone only confirms presence of fixture binary.

---

## `sources/base-system/e2fsprogs/tests/f_dupdot/name`

**Purpose**
- Human-readable short description of the test case.

**Important symbols / configuration**
- Text: `duplicate '.' and '..' entries`.

**Dependencies**
- Likely consumed by e2fsprogs test framework for listing/report labeling.

**Integration role**
- Metadata for test identification; aligns with behavior validated by `expect.1`/`expect.2`.

**Risks**
- Minimal technical risk; only naming clarity/consistency concern.

**Study notes**
- Confirms test intent succinctly and matches observed diagnostics exactly.

