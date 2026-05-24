# Research: sources/base-system/e2fsprogs/tests/t_disable_csum_seed/script

Source group: `group-001935-d8b53f5adaa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_disable_csum_seed/expect`

### Purpose
Golden-output file for the test. It defines the exact observable behavior when toggling `metadata_csum_seed` on an ext filesystem and running `fsck`.

### Important Symbols / Configuration
- Fixed filesystem UUID: `6b33f586-a183-4383-921d-30da3fef2e5c` (must remain stable through toggles).
- Expected checksum seed when enabled: `0x3ba62721`.
- `fsck returns 0` appears after both verification passes.

### Dependencies
- Indirectly depends on output format of `dumpe2fs` and the test script’s grep filter for `UUID` and `Checksum seed`.
- Depends on deterministic behavior of checksum seed derivation for the fixed UUID.

### Integration Role
- Used by `cmp -s $OUT $EXP` in the test script as the pass/fail oracle.
- Encodes regression expectations for `tune2fs -O metadata_csum_seed` and `-O ^metadata_csum_seed`.

### Risks
- Fragile against formatting/text changes in `dumpe2fs` output.
- If seed computation changes across versions/platforms, test may fail despite functional correctness.
- Any change to UUID or feature defaults invalidates expected transcript.

### Study Notes
- The key invariant is: UUID unchanged across enable/disable cycle.
- Enabling shows `Checksum seed`, disabling removes it, while `fsck` remains clean (`0`).


## FILE: `sources/base-system/e2fsprogs/tests/t_disable_csum_seed/script`

### Purpose
Shell test that creates a small filesystem image, toggles `metadata_csum_seed` via `tune2fs`, validates with `fsck`, captures filtered metadata, and compares against expected output.

### Important Symbols / Configuration
- `test_description="disable csum seed via tune2fs"`.
- Temp image: `dd ... bs=1k count=512` (512 KiB).
- Filesystem creation:
  - `$MKE2FS -O metadata_csum,^metadata_csum_seed`
  - `-U 6b33f586-a183-4383-921d-30da3fef2e5c` (fixed UUID)
- Feature toggles:
  - Enable: `$TUNE2FS -O metadata_csum_seed`
  - Disable: `$TUNE2FS -O ^metadata_csum_seed`
- Observation capture:
  - `$DUMPE2FS ... | $EGREP '(Checksum seed:|UUID)'`
- Validation:
  - `$FSCK $FSCK_OPT -fy`
  - Exit code appended (`fsck returns $?`)
  - Final oracle: `cmp -s $OUT $EXP`

### Dependencies
- Harness-provided env vars/tools: `$TMPFILE`, `$test_name`, `$test_dir`, `$MKE2FS`, `$TUNE2FS`, `$DUMPE2FS`, `$FSCK`, `$EGREP`, `$DIFF_OPTS`.
- Standard shell utilities: `dd`, `cmp`, `diff`, `rm`, `touch`, `trap`.

### Integration Role
- Regression test in e2fsprogs test suite for safe runtime transition of checksum-seed feature.
- Produces `.ok` marker or `.failed` diff artifact for harness consumption.

### Risks
- No explicit command error checks before later steps; failures can cascade into misleading diffs.
- Tiny filesystem size could expose edge behavior; test assumes all needed features fit.
- Regex capture is narrow; semantic issues outside UUID/seed/fsck status are not detected.
- Output matching is exact; benign output wording changes break test.

### Study Notes
- Test intentionally starts with `metadata_csum` enabled but `metadata_csum_seed` disabled, then validates bidirectional toggling.
- It verifies both metadata visibility (`dumpe2fs`) and structural consistency (`fsck -fy`).
- Uses deterministic UUID to keep expected checksum seed stable for transcript comparison.

