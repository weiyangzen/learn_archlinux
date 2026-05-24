# Research: sources/base-system/e2fsprogs/tests/f_inode_ea_collision/image.gz

Source group: `group-001732-60316638ea6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_inode_ea_collision/expect.1`

**Purpose**
- Golden output for the *first* `e2fsck` pass in this test case, where corruption is detected and repaired.

**Important symbols/configuration**
- Detects EA corruption on specific inodes: `12`, `13`, `14`.
- Error text: `extended attribute is corrupt (allocation collision)`.
- Repair interaction is scripted as accepted: `Clear? yes`.
- Confirms mutation: `***** FILE SYSTEM WAS MODIFIED *****`.
- Expected return code: `Exit status is 1` (non-clean filesystem / repairs performed).

**Dependencies**
- Depends on deterministic `e2fsck` message formatting and pass order (`Pass 1`..`Pass 5`).
- Coupled to a crafted filesystem image that triggers inode EA allocation collisions.

**Integration role**
- Validates that fsck both *finds* and *fixes* inode EA allocation-collision corruption, and reports modified-state semantics correctly.

**Risks**
- Brittle against output wording/punctuation changes in `e2fsck`.
- Inode-number specificity can break if fixture generation changes.
- Locale differences could invalidate string matching if tests are not locale-pinned.

**Study notes**
- `Exit status 1` here is intentional and part of success criteria for first-pass repair tests.

---

### `sources/base-system/e2fsprogs/tests/f_inode_ea_collision/expect.2`

**Purpose**
- Golden output for a *follow-up* `e2fsck` run after repairs, proving the filesystem is now clean.

**Important symbols/configuration**
- Same pass progression (`Pass 1`..`Pass 5`) but no corruption diagnostics.
- No “FILE SYSTEM WAS MODIFIED” banner.
- Expected return code: `Exit status is 0`.

**Dependencies**
- Depends on prior successful repair state (typically from run matching `expect.1`).
- Uses same filesystem statistics line (`14/128 files`, `18/512 blocks`) as stable post-fix baseline.

**Integration role**
- Provides idempotence check: once repaired, rerun should be clean and non-modifying.

**Risks**
- Also brittle to output text drift.
- If prior run state is not correctly persisted/reset between steps, this expectation can fail for harness reasons rather than fsck logic.

**Study notes**
- Paired with `expect.1`, this forms a two-phase regression pattern: detect/fix -> verify clean.

---

### `sources/base-system/e2fsprogs/tests/f_inode_ea_collision/image.gz`

**Purpose**
- Compressed test fixture containing the corrupted filesystem image used to trigger inode EA allocation-collision behavior.

**Important symbols/configuration**
- Binary gzip payload (`.gz`), not human-readable in-place.
- Encodes the exact on-disk state required for deterministic reproduction.

**Dependencies**
- Consumed by the e2fsprogs test harness (decompression + fsck invocation workflow).
- Tightly coupled to expectations in `expect.1` and `expect.2`.

**Integration role**
- Acts as the canonical repro artifact for this regression scenario.

**Risks**
- Opaque binary fixture is hard to review/maintain.
- Any accidental regeneration can shift inode layout/messages and break golden outputs.
- Potential cross-version fragility if fsck behavior changes while fixture stays fixed.

**Study notes**
- For deeper analysis, inspect decompressed image with ext filesystem tooling; current file alone does not expose internal structure.

---

### `sources/base-system/e2fsprogs/tests/f_inode_ea_collision/name`

**Purpose**
- Human-readable short descriptor of the test case.

**Important symbols/configuration**
- Content: `collisions in the inode ea area`.

**Dependencies**
- Likely consumed by test listing/reporting scripts in the e2fsprogs test framework.

**Integration role**
- Documents intent and improves discoverability in aggregated test outputs.

**Risks**
- Minimal functional risk; mostly metadata.
- Terminology is concise but assumes familiarity with “inode EA” (extended attributes).

**Study notes**
- Confirms the scenario focus aligns with diagnostics in `expect.1` (inode extended attribute allocation collisions).

