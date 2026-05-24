# Research: sources/base-system/e2fsprogs/tests/t_format_csum_seed/expect

Source group: `group-001946-30ff7f00fda4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/t_format_csum_seed/expect`

### Purpose
Golden output for the `t_format_csum_seed` test. It defines the exact observable behavior expected from formatting an ext filesystem with `metadata_csum_seed`, changing UUID, and running fsck.

### Important Symbols / Configuration
- Fixed initial UUID: `6b33f586-a183-4383-921d-30da3fef2e5c`
- New UUID after `tune2fs -U`: `1dd136c6-e47a-4833-9bf5-519f8aacabe4`
- Expected checksum seed remains constant: `0x3ba62721`
- Expected fsck status line: `fsck returns 0`

### Dependencies
- Consumed by test harness via `cmp` against generated log.
- Depends on stable text format from `dumpe2fs` output lines matching `UUID` and `Checksum seed`.

### Integration Role
Acts as the pass/fail oracle for the script. Any change in csum seed handling, UUID mutation behavior, fsck result, or output formatting can break comparison.

### Risks
- Brittle to formatting changes in tool output (even if functionality is correct).
- Assumes deterministic checksum seed for this setup.
- Locale/output variation could cause false negatives.

### Study Notes
- Core invariant encoded here: UUID changes, checksum seed does **not**.
- This test targets regression around `metadata_csum_seed` persistence semantics.

---

## FILE: `sources/base-system/e2fsprogs/tests/t_format_csum_seed/script`

### Purpose
Shell test that validates ext filesystem behavior with `metadata_csum_seed`: create FS with explicit UUID, change UUID, run fsck, and verify checksum seed stability.

### Important Symbols / Configuration
- `test_description="format with csum_seed"`
- Scratch image creation: `dd ... bs=1k count=512` (512 KiB file-backed FS target)
- Feature flags at mkfs time: `-O metadata_csum,metadata_csum_seed`
- Explicit initial UUID (`mke2fs -U ...`) and later replacement (`tune2fs -U ...`)
- Output capture:
  - `OUT=$test_name.log`
  - Expected file: `EXP=$test_dir/expect`
  - Filtering: `egrep '(Checksum seed:|UUID)'`
- Fsck invocation: `$FSCK $FSCK_OPT -fy $TMPFILE`, then record exit code.
- Final assertion: `cmp -s $OUT $EXP`; on failure writes diff to `$test_name.failed`.

### Dependencies
- Test harness-provided env vars/tools: `TMPFILE`, `MKE2FS`, `DUMPE2FS`, `TUNE2FS`, `FSCK`, `FSCK_OPT`, `EGREP`, `DIFF_OPTS`, `test_name`, `test_dir`.
- Standard shell utilities: `dd`, `rm`, `cmp`, `diff`, `touch`, `trap`.

### Integration Role
Part of e2fsprogs regression suite; verifies interoperability of mkfs/tune2fs/fsck around checksum-seed metadata when UUID changes. Produces `.ok`/`.failed` artifacts for harness consumption.

### Risks
- Exit status capture for fsck is immediate and correct, but any extra command inserted before `echo "fsck returns $?"` would break that logic.
- Test is tightly coupled to exact `dumpe2fs` field labels.
- Small image size may rely on mkfs defaults staying compatible.
- Uses deprecated `egrep` spelling (portability concern in stricter environments).

### Study Notes
- Test validates semantic invariant rather than raw metadata bytes: checksum seed persistence across UUID rewrite and fsck.
- Good example of black-box regression style: orchestrate tools, filter key lines, compare to golden file.

