# Research: sources/base-system/e2fsprogs/tests/f_baddir2/image.gz

Source group: `group-001612-bb56e3258867`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_baddir2/expect.1`

- **Purpose**: Golden expected output for a test run where `e2fsck` finds directory corruption and performs repair.
- **Important symbols/configuration**:
  - `Pass 1..5` sequence matches standard `e2fsck` phases.
  - Critical diagnostic: `Directory inode 12, block #0, offset 60: directory corrupted`.
  - Interactive repair path is encoded via `Salvage? yes`.
  - Expected mutation markers: `***** FILE SYSTEM WAS MODIFIED *****` and `Exit status is 1`.
- **Dependencies**: Consumed by test harness logic that compares actual checker output and exit code against this exact transcript.
- **Integration role**: Validates the “detect + salvage” branch for bad directory entries, including non-zero exit when fs changes are made.
- **Risks**:
  - Output-text brittleness across `e2fsck` versions/locales.
  - Any change in inode/block numbering or prompt wording can cause false test failures.
- **Study notes**: Compare with `expect.2` to see pre/post-repair behavior; this file captures the first corrective run.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_baddir2/expect.2`

- **Purpose**: Golden expected output for a follow-up clean run after salvage.
- **Important symbols/configuration**:
  - Same `Pass 1..5` flow, but no corruption or salvage prompt.
  - No “filesystem modified” banner.
  - `Exit status is 0` confirms clean state.
- **Dependencies**: Same harness comparison mechanism as `expect.1`.
- **Integration role**: Confirms idempotence and successful repair persistence: after fixing once, subsequent check should be clean.
- **Risks**:
  - Same text-fragility risk as `expect.1`.
  - If repair logic changes to still emit warnings, this expectation may drift.
- **Study notes**: Together with `expect.1`, forms a two-step regression pattern: repair pass then verification pass.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_baddir2/image.gz`

- **Purpose**: Compressed filesystem image fixture used to reproduce the bad-directory condition.
- **Important symbols/configuration**:
  - Binary gzip payload (`image.gz`), not human-readable in provided chunk.
  - Likely contains crafted metadata to trigger corruption at a deterministic location.
- **Dependencies**:
  - Requires test harness tooling to decompress/mount or feed into `e2fsck` test driver.
  - Implicit dependency on stable fixture generation and byte-level integrity.
- **Integration role**: Primary test input backing both expected-output transcripts (`expect.1`, `expect.2`).
- **Risks**:
  - Opaque binary fixture is hard to review; corruption or accidental regeneration may silently alter behavior.
  - Compression/content changes can invalidate expected inode/block references.
- **Study notes**: For deeper analysis, inspect decompressed image and test driver script that invokes `e2fsck` with this fixture.

---

### FILE: `sources/base-system/e2fsprogs/tests/f_baddir2/name`

- **Purpose**: Human-readable test title/descriptor.
- **Important symbols/configuration**: Content is `salvage last directory entry`, succinctly naming scenario focus.
- **Dependencies**: Used by test listing/reporting infrastructure for labeling.
- **Integration role**: Documents intent of fixture + expectations; improves maintainability when scanning test suites.
- **Risks**: Minimal technical risk; only ambiguity risk if wording diverges from actual fixture behavior.
- **Study notes**: Name aligns with `expect.1` salvage prompt and confirms this test targets repair of a terminal directory entry issue.

