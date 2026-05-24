# Research: sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/data/gshadow

Source group: `group-004853-1cf668e51955`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/data/gshadow`

### Purpose
Test fixture for `grpck`/`cktools` behavior around group database consistency.  
From the path name (`05_grpck_missing_field_group_keep`), this `gshadow` file is likely paired with a `group` fixture to verify how `grpck` handles missing/invalid group fields while preserving (`keep`) existing `gshadow` structure.

### Important symbols / configuration
- File format is `group_name:password:admins:members`.
- Most entries use:
  - `*` in password field (locked/no usable group password).
  - Empty admins and members fields (`::`).
- Two entries use `x` password marker:
  - `crontab:x::`
  - `Debian-exim:x::`
- Broad set of standard system groups is represented (`root`, `daemon`, `sudo`, `audio`, `video`, `nogroup`, etc.), giving realistic baseline coverage.

### Dependencies
- Consumed by shadow-utils test tooling (`grpck` test harness under `tests/cktools`).
- Implicitly depends on a companion `group` file in the same test case directory for cross-file validation (name alignment, field completeness checks).

### Integration role
- Acts as controlled input to regression-test parsing and consistency checks.
- Supports verification that `grpck` does not incorrectly rewrite or drop valid `gshadow` rows when related `group` anomalies are present.

### Risks / edge cases
- Mixed password markers (`*` vs `x`) may trigger different policy paths; tests must assert intended behavior explicitly.
- Empty admin/member fields everywhere reduce coverage of non-empty membership parsing.
- If companion `group` entries diverge from this list, failures may reflect fixture mismatch rather than parser defects.

### Study notes
- Useful as a “mostly-empty-but-valid” `gshadow` baseline.
- For deeper understanding, compare against:
  1. The paired `group` fixture in this test case.
  2. Expected-output/assertion files for this case.
  3. Neighboring `grpck` test directories to see what variant this case isolates.

