# Research: sources/base-system/e2fsprogs/tests/f_badprimary/expect.1

Source group: `group-001619-2c372cab6d78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_badprimary/expect.1`

**Purpose**
- Golden expected output for a **first `e2fsck` run** against a crafted filesystem where bad blocks overlap critical metadata (primary superblock and primary group descriptor block).
- Captures an **interactive repair path** where prompts are answered `yes` (`Clear? yes`), and the filesystem is modified.

**Important symbols / configuration**
- Key diagnostics:
  - `The primary superblock (1) is on the bad block list.`
  - `Block 2 in the primary group descriptors is on the bad block list`
- Repair interaction markers:
  - `Clear? yes` (appears for both conditions)
- Status markers:
  - `***** FILE SYSTEM WAS MODIFIED *****`
  - `Exit status is 1` (fsck changed filesystem; non-clean return expected in many fsck conventions)

**Dependencies**
- Depends on `e2fsck` message text and pass sequencing (`Pass 1`..`Pass 5`).
- Implicitly depends on the fixture image content (`image.gz`) and test harness feeding affirmative input.

**Integration role**
- Acts as baseline oracle for test scenario “bad blocks in primary metadata”; validates that:
  - corruption is detected,
  - warning/explanation text is emitted,
  - chosen remediation path is applied,
  - first-run exit status reflects modification.

**Risks**
- Highly brittle to wording/punctuation/line-break changes in `e2fsck` output.
- Locale/output-format changes could cause false negatives.
- If fsck return-code policy changes, `Exit status is 1` assertion may fail despite correct repair behavior.

**Study notes**
- This file demonstrates a two-phase test design: first run repairs and modifies; second run (see `expect.2`) should be clean.
- The warning text encodes domain semantics: clearing bad-block entries for primary metadata is a “best effort” with no guarantees.

---

## `sources/base-system/e2fsprogs/tests/f_badprimary/expect.2`

**Purpose**
- Golden expected output for a **follow-up `e2fsck` run** after repairs from phase 1, verifying idempotent clean state.

**Important symbols / configuration**
- Only normal pass progression (`Pass 1`..`Pass 5`) and final usage line.
- No prompts, no modification banner.
- `Exit status is 0` indicates clean filesystem check.

**Dependencies**
- Depends on prior successful mutation from phase-1 run (`expect.1` scenario).
- Depends on stable pass labels and summary format from `e2fsck`.

**Integration role**
- Confirms that prior fixes persist and that the filesystem is now consistent without intervention.
- Provides regression guard against partial/unstable repairs.

**Risks**
- Same output-string brittleness as `expect.1`.
- If upstream changes classify “already repaired” runs differently in exit codes, this may need update.

**Study notes**
- Together with `expect.1`, this encodes a classic fsck test pattern: **repair run then verification run**.

---

## `sources/base-system/e2fsprogs/tests/f_badprimary/image.gz`

**Purpose**
- Compressed binary fixture used as the test filesystem image for this scenario.

**Important symbols / configuration**
- `file`/`gzip -l` metadata:
  - gzip member name: `image`
  - compressed size: `374` bytes
  - uncompressed size: `102400` bytes (100 KiB)
- Very high compression ratio implies sparse/repetitive test image data.

**Dependencies**
- Consumed by the test harness and `e2fsck` tooling.
- Coupled to expected outputs in `expect.1` and `expect.2`.

**Integration role**
- Encodes the precise on-disk corruption/setup needed to trigger bad-primary-metadata behavior deterministically.
- Source-of-truth test input; textual expectations are downstream of this artifact.

**Risks**
- Binary fixture is opaque in diffs/reviews; corruption or accidental regeneration is hard to audit.
- Platform/tool differences in image creation could alter fsck behavior unexpectedly.
- If compression/container handling in tests changes, fixture loading may break independent of fsck logic.

**Study notes**
- Keep fixture immutable unless intentionally regenerating all related expectations.
- Any fixture update should be paired with rerun/rebaseline of both expected transcripts.

---

## `sources/base-system/e2fsprogs/tests/f_badprimary/name`

**Purpose**
- Human-readable test title: `bad blocks in the primary superblock and group descriptors`.

**Important symbols / configuration**
- Scenario descriptor aligns directly with diagnostics asserted in `expect.1`.

**Dependencies**
- Used by test listing/reporting infrastructure (naming/metadata consumption by harness).

**Integration role**
- Provides concise semantic label for the test case, aiding triage when failures are reported.

**Risks**
- Low technical risk; drift risk if description no longer matches fixture/expectations after future edits.

**Study notes**
- Name accurately documents scope: primary metadata (superblock + group descriptors), not generic bad-block handling.

