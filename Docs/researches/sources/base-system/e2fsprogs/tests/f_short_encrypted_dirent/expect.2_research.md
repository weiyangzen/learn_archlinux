# Research: sources/base-system/e2fsprogs/tests/f_short_encrypted_dirent/expect.2

Source group: `group-001788-8647c305d627`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_short_encrypted_dirent/expect.1`
- **Purpose**: Golden output for the first `e2fsck` pass on a deliberately corrupted filesystem image (pre-repair state).
- **Important symbols/configuration**:
  - Contains the key diagnostic: `Encrypted entry 'motd' in /get_shorty (12) is too short.`
  - Interactive repair decisions are captured as `yes` responses (`Clear? yes`, `Connect to /lost+found? yes`, `Fix? yes`), consistent with harness default `FSCK_OPT=-yf`.
  - Expects non-zero result: `Exit status is 1` (filesystem errors found/fixed).
  - Expects mutation marker: `***** FILE SYSTEM WAS MODIFIED *****`.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` against first-run log (`OUT1`) after `filter.sed` normalization.
  - Test selection/execution comes via `test_one.in` + default `tests/defaults/f_script` (which sources `run_e2fsck`).
- **Integration role**: Validates detection and repair behavior for short encrypted dirent corruption, plus related fallout (unattached inode/refcount fixups).
- **Risks**:
  - String-level brittleness: minor output text/order changes in `e2fsck` can fail test.
  - Semantic coupling: inode numbers (`12`, `13`) are fixture-specific; image regeneration can invalidate expectations.
- **Study notes**:
  - The test intentionally allows and expects repairs in pass 1, then relies on second run cleanliness (`expect.2`).
  - Good reference for encrypted directory entry consistency checks and how fsck escalates secondary repairs.

### FILE: `sources/base-system/e2fsprogs/tests/f_short_encrypted_dirent/expect.2`
- **Purpose**: Golden output for the second `e2fsck` pass (post-repair verification state).
- **Important symbols/configuration**:
  - No repair prompts or corruption diagnostics.
  - Expects clean 5-pass completion.
  - Expects `Exit status is 0`.
- **Dependencies**:
  - Compared by `run_e2fsck` against second-run log (`OUT2`) after filtering.
  - Driven by `SECOND_FSCK_OPT=-yf` default, though no fixes should be needed.
- **Integration role**: Asserts idempotence/stability: first run repairs must fully converge by second run.
- **Risks**:
  - Still sensitive to harmless formatting/message drift in `e2fsck`.
  - If first-pass behavior changes (new checks/fixes), this file can become stale.
- **Study notes**:
  - Use together with `expect.1`; alone it does not prove the specific corruption path was exercised.

### FILE: `sources/base-system/e2fsprogs/tests/f_short_encrypted_dirent/image.gz`
- **Purpose**: Compressed filesystem fixture that encodes the corruption scenario under test.
- **Important symbols/configuration**:
  - `gzip` payload; original uncompressed size is `102400` bytes.
  - Decompresses to Linux ext filesystem image (`ext2 filesystem data`, with ext4-style features reported: extents/64bit/large files/huge files).
- **Dependencies**:
  - `run_e2fsck` uses this as default `IMAGE`, decompresses to a temp file, and runs `e2fsck` twice.
- **Integration role**: Single source of truth for on-disk corruption layout that triggers the short encrypted dirent diagnostic.
- **Risks**:
  - Binary fixture opacity: difficult to review/maintain without reconstruction tooling.
  - Environment/toolchain drift (feature handling differences) can alter fsck output against same image.
- **Study notes**:
  - If behavior must be updated, regenerate `expect.*` from this exact image first; only rebuild image when intentionally changing scenario coverage.

### FILE: `sources/base-system/e2fsprogs/tests/f_short_encrypted_dirent/name`
- **Purpose**: Human-readable test description shown by the harness.
- **Important symbols/configuration**:
  - Content: `short encrypted directory entry`.
- **Dependencies**:
  - Read by `test_one.in` as `test_description` and included in pass/fail line output.
- **Integration role**: Improves test report readability; does not affect test mechanics.
- **Risks**:
  - Minimal technical risk; only reporting clarity risk if stale/misleading.
- **Study notes**:
  - Keep aligned with the exact corruption being asserted in `expect.1`.

