# Research: sources/base-system/e2fsprogs/tests/f_misstable/image.gz

Source group: `group-001751-ef49aab3ce63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_misstable/expect.1`
- **Purpose**: Golden output for the first `e2fsck` pass on a deliberately corrupted filesystem (“missing inode table” case).
- **Important symbols/content**:
  - Detects broken group descriptor / inode table placement (`bad block for inode table`, `Inode table for group 1 is not in group (block 0)`).
  - Exercises interactive repair flow (`Relocate? yes`, multiple `Fix? yes`, `Clear? yes`).
  - Verifies restart behavior after metadata relocation (`Restarting e2fsck from the beginning...`).
  - Expected terminal state: filesystem modified + `Exit status is 1`.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` against first-run log (`OUT1` vs `expect.1`).
  - Output is normalized through `tests/filter.sed` before comparison.
- **Integration role**:
  - Validates that `e2fsck -yf` performs aggressive repair and reports the expected first-run “modified/error-found” semantics.
- **Risks**:
  - Highly brittle to message wording/order changes in `e2fsck`.
  - Sensitive to prompt/answer behavior and locale; harness forces `LC_ALL=C` to reduce this.
- **Study notes**:
  - Key invariants are: relocation happens, pass restarts, cleanup/fixups occur, first pass exits nonzero.

### `sources/base-system/e2fsprogs/tests/f_misstable/expect.2`
- **Purpose**: Golden output for the second `e2fsck` pass after repairs from pass 1.
- **Important symbols/content**:
  - Clean 5-pass traversal with no fix prompts.
  - Final summary unchanged object counts and `Exit status is 0`.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` as second-run log (`OUT2` vs `expect.2`).
- **Integration role**:
  - Confirms idempotence: once repaired, re-running `e2fsck` should be clean.
- **Risks**:
  - Also brittle to output-format drift.
- **Study notes**:
  - Together with `expect.1`, this establishes the “repair then clean” contract for this corruption class.

### `sources/base-system/e2fsprogs/tests/f_misstable/image.gz`
- **Purpose**: Compressed seed filesystem image that reproduces the missing-inode-table corruption scenario.
- **Important symbols/configuration**:
  - Gzip payload; `file` reports original size modulo `2^32` as `12288000`.
  - Decompressed data is recognized as **ext2 filesystem**.
- **Dependencies**:
  - Default input image for `run_e2fsck` (`IMAGE=$test_dir/image.gz` unless overridden).
  - Decompressed into test temp file via `gunzip < $IMAGE > $TMPFILE`.
- **Integration role**:
  - Provides deterministic corrupted metadata state consumed by first and second fsck runs.
- **Risks**:
  - Opaque binary fixture: hard to review semantically without regeneration script.
  - Potential portability/version sensitivity if fsck heuristics evolve.
- **Study notes**:
  - No local `mkimage.sh` is provided here; provenance is implicit, so fixture maintenance depends on external historical knowledge/tooling.

### `sources/base-system/e2fsprogs/tests/f_misstable/name`
- **Purpose**: Human-readable test description string: `missing inode table`.
- **Important symbols/content**:
  - Single-line label consumed by test runner for status output.
- **Dependencies**:
  - Read by `tests/test_one` into `test_description`.
- **Integration role**:
  - Improves reporting (`<test_name>: missing inode table: ok/failed`) and triage readability.
- **Risks**:
  - Minimal technical risk; stale wording can mislead if fixture intent changes.
- **Study notes**:
  - Keep aligned with actual corruption semantics demonstrated in `expect.1`.

