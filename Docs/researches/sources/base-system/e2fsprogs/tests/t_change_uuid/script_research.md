# Research: sources/base-system/e2fsprogs/tests/t_change_uuid/script

Source group: `group-001927-00dbe87e06e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/t_change_uuid/expect`

- **Purpose**: Golden output for the `t_change_uuid` regression test, defining exact expected log lines.
- **Important symbols/config**:  
  - Initial UUID: `6b33f586-a183-4383-921d-30da3fef2e5c`  
  - Updated UUID: `a61be2e0-b3b8-4fbc-b2cd-d84b306b9731`  
  - Expected fsck result line: `fsck returns 0`
- **Dependencies**: Indirectly depends on the test script’s log format and `dumpe2fs` filtered output content.
- **Integration role**: Used by `cmp -s $OUT $EXP` as the pass/fail oracle; any output drift breaks test success.
- **Risks**: Brittle against output wording/format changes in tools or script; UUID values are hardcoded and tightly coupled to script.
- **Study notes**: Absence of `Checksum seed:` lines here implies this scenario expects UUID-only matches for a non-`metadata_csum` filesystem.

### FILE: `sources/base-system/e2fsprogs/tests/t_change_uuid/script`

- **Purpose**: Validates `tune2fs -U` UUID updates on filesystems created without `metadata_csum`/`metadata_csum_seed`, then checks fsck cleanliness.
- **Important symbols/config**:  
  - `test_description="change uuid on a pre-metadata-csum"`  
  - Creates 512 KiB image via `dd` into `$TMPFILE`.  
  - `mke2fs` flags: `-O ^metadata_csum,^metadata_csum_seed -U <old-uuid> -F`.  
  - UUID mutation: `tune2fs -U <new-uuid>`.  
  - Verification pipeline: `dumpe2fs | egrep '(Checksum seed:|UUID)'`.  
  - Health check: `$FSCK $FSCK_OPT -fy` and logged exit code.
- **Dependencies**: Relies on harness-provided env vars/tools: `$MKE2FS`, `$DUMPE2FS`, `$TUNE2FS`, `$FSCK`, `$EGREP`, `$TMPFILE`, `$test_name`, `$test_dir`, `$DIFF_OPTS`.
- **Integration role**: Standard e2fsprogs test pattern: generate `$OUT`, compare with `expect`, emit `.ok` or `.failed` artifact for suite aggregation.
- **Risks**:  
  - Output-format sensitivity due to exact compare against `expect`.  
  - Uses fixed UUID literals; accidental edits to one side (script/expect) cause false failures.  
  - Small image size may expose environment/tool-version behavior differences if minimum fs layout constraints change.
- **Study notes**:  
  - This is a regression-style behavioral test, not property-based validation.  
  - It intentionally checks end-to-end consistency: create -> mutate UUID -> fsck -> confirm UUID persists with clean fsck exit.

