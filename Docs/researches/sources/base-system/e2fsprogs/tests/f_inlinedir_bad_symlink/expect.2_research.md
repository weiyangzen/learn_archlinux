# Research: sources/base-system/e2fsprogs/tests/f_inlinedir_bad_symlink/expect.2

Source group: `group-001730-54fef566658b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedir_bad_symlink/expect.1`

- **Purpose**
  - Golden output for the **first** `e2fsck` pass on a deliberately corrupted test image.
  - Confirms detection and repair prompt for an invalid symlink in an inline-directory scenario.

- **Important symbols / configuration**
  - `Pass 2: Checking directory structure` is where the fault is reported.
  - Diagnostic text: `Symlink /a/7 (inode #19) is invalid.`
  - Interactive repair decision is captured as `Clear? yes`.
  - Expected mutation markers:
    - `***** FILE SYSTEM WAS MODIFIED *****`
    - `Exit status is 1` (non-clean first run due to repairs).

- **Dependencies**
  - Depends on stable `e2fsck` message formatting and pass ordering.
  - Tied to the paired filesystem artifact `image.gz`.

- **Integration role**
  - Acts as regression oracle for “broken then fixed” behavior on first check.
  - Used with `expect.2` to validate two-phase convergence (repair then clean).

- **Risks**
  - Brittle against message wording/localization/output-format changes.
  - inode/path-specific assertions (`/a/7`, `#19`) can fail if test image generation changes.

- **Study notes**
  - This file encodes both detection and operator-approved remediation path, not just error presence.


### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedir_bad_symlink/expect.2`

- **Purpose**
  - Golden output for the **second** `e2fsck` pass after prior repair.
  - Verifies filesystem is now clean.

- **Important symbols / configuration**
  - No symlink error line appears.
  - No “FILE SYSTEM WAS MODIFIED” line.
  - `Exit status is 0` confirms clean post-repair state.

- **Dependencies**
  - Semantically depends on first-run repair represented by `expect.1`.
  - Uses the same test image lineage after mutation.

- **Integration role**
  - Confirms idempotence/convergence: once fixed, recheck succeeds without further edits.

- **Risks**
  - Same output-format brittleness as `expect.1`.
  - Any unintended residual metadata changes could break strict output matching.

- **Study notes**
  - Together with `expect.1`, this captures the canonical e2fsck regression pattern: fail+fix, then pass.


### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedir_bad_symlink/image.gz`

- **Purpose**
  - Compressed ext filesystem fixture containing the crafted corruption case.

- **Important symbols / configuration**
  - `file` metadata: gzip stream named `image`, mtime `2023-06-14 19:11:11`.
  - `gzip -l` shows uncompressed size `819200` bytes (800 KiB), compressed size `1797` bytes.

- **Dependencies**
  - Consumed by test harness logic that unpacks and runs `e2fsck` comparisons (consistent with e2fsprogs test conventions and `tests/Makefile.in` test-generation workflow).

- **Integration role**
  - Ground-truth binary input that drives deterministic reproduction of inline-dir bad-symlink behavior.
  - Must stay aligned with both `expect.1` and `expect.2`.

- **Risks**
  - Binary fixture opacity: hard to review diffs semantically.
  - Regenerating fixture without updating expectations (or vice versa) causes false regressions.
  - Compression metadata changes can produce noisy diffs even if filesystem payload is functionally same.

- **Study notes**
  - Keep fixture provenance documented when regenerated (tool version, steps), since textual expectations are highly coupled to this image.


### FILE: `sources/base-system/e2fsprogs/tests/f_inlinedir_bad_symlink/name`

- **Purpose**
  - Human-readable test description: `bad symlink in an inline directory`.

- **Important symbols / configuration**
  - Single-line label used for test identification/report readability.

- **Dependencies**
  - Organizational dependency only (test discovery/reporting context), not behavioral logic.

- **Integration role**
  - Serves as concise metadata tying fixture + expectations to the scenario under test.

- **Risks**
  - Minimal technical risk; ambiguity risk only if description diverges from actual fixture semantics.

- **Study notes**
  - The name matches the two-phase expectations exactly and is a reliable quick index for this regression case.

