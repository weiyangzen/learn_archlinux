# Research: sources/base-system/e2fsprogs/tests/t_project_2off/script

Source group: `group-001953-856a3051eeb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/t_project_2off/name`
**Purpose**
- Human-readable test description: “disable project using tune2fs”.
- Acts as metadata for test listings/reporting in the e2fsprogs test harness.

**Important symbols/configuration**
- Plain text only; no executable logic.

**Dependencies**
- Indirectly depends on harness conventions that read `name` files per test directory.

**Integration role**
- Labels this case as a feature-toggle regression test around `project` quota feature removal.

**Risks**
- Minimal technical risk; only naming clarity risk if description drifts from script behavior.

**Study notes**
- Use this file to quickly map intent before reading `script`.

---

### FILE: `sources/base-system/e2fsprogs/tests/t_project_2off/script`
**Purpose**
- Verifies filesystem integrity after disabling the `project` feature via `tune2fs`.
- Flow: create fs with `quota,project` enabled → disable `project` (`-O ^project`) → run `e2fsck`.

**Important symbols/configuration**
- `FSCK_OPT=-yf`: force fsck and auto-fix.
- `QUOTA` gate: skips test unless quota support is enabled in environment.
- Core tool vars from harness: `$MKE2FS`, `$TUNE2FS`, `$FSCK`.
- FS creation flags:
  - `-O quota,project` enables target features initially.
  - `-I 256 -b 4096 -o Linux` fixes inode size/block size/creator OS.
- Output/markers:
  - Log: `$test_name.log`
  - Failure marker: `$test_name.failed`
  - Success marker: `$test_name.ok`

**Dependencies**
- e2fsprogs binaries (`mke2fs`, `tune2fs`, `e2fsck`) exposed via harness vars.
- Harness-provided vars/functions: `test_name`, `test_description`, `TMPFILE`, return-code handling.

**Integration role**
- Regression coverage for feature-bit transitions in ext4 metadata.
- Ensures disabling `project` does not leave inconsistencies that cause `e2fsck` failure.

**Risks**
- Message typo: failure text says “with project enabled failed” after disabling `project`; may confuse triage.
- Destructive fsck mode (`-y`) can mask borderline issues by auto-repairing rather than surfacing strict failures.
- Skip-on-`QUOTA!=y` can reduce coverage in misconfigured CI environments.

**Study notes**
- Key expected behavior is fsck exit `0` after toggle-off.
- Useful companion checks (outside this script) would include validating resulting feature flags and quota inode state explicitly.

