# Research: sources/base-system/e2fsprogs/tests/m_mkfs_overhead/script

Source group: `group-001881-686d25d88c0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/m_mkfs_overhead/expect`

### Purpose
Defines the exact expected stderr/stdout line for the test case: mkfs should fail inode allocation/superblock setup under the chosen parameters.

### Important symbols/configuration
- Single golden line:
  - `test.img: Cannot create filesystem with requested number of inodes while setting up superblock`
- Uses normalized image name `test.img` (the script rewrites real temp path to this token).

### Dependencies
- Consumed by the test driver script via `cmp` against generated log output.
- Relies on upstream message text stability from `mke2fs`.

### Integration role
Acts as the assertion oracle for `m_mkfs_overhead`: this test passes only if output matches this failure condition exactly.

### Risks
- Very brittle to wording/punctuation changes in `mke2fs` diagnostics.
- Potential locale sensitivity if messages are translated.
- Any additional warning lines can break exact comparison.

### Study notes
This file confirms the test is negative-path focused: expected behavior is rejection due to inode count constraints during superblock setup.

---

## FILE: `sources/base-system/e2fsprogs/tests/m_mkfs_overhead/script`

### Purpose
Runs a targeted `mke2fs` invocation to validate block-group overhead/inode calculation behavior, then compares filtered output against `expect`.

### Important symbols/configuration
- `test_description="test bg overhead calculation"`
- `FS_SIZE=1024`
- `MKE2FS_OPTS="-o hurd -b 1024 -m 0 -g 256 -N 3745"`
  - Key stressors: small FS/block size, explicit inode count (`-N 3745`), group size (`-g 256`), no reserved blocks (`-m 0`), and fs OS-type options.
- Environment controls:
  - `MKE2FS_SKIP_PROGRESS=true`
  - `MKE2FS_SKIP_CHECK_MSG=true`
  - Reduce nondeterministic output noise.
- Output normalization:
  - `sed -f $cmd_dir/filter.sed -e "s;$TMPFILE;test.img;"`

### Dependencies
- Harness-provided vars/tools: `$MKE2FS`, `$TMPFILE`, `$test_name`, `$test_dir`, `$cmd_dir/filter.sed`, `$DIFF_OPTS`.
- Shell utilities: `sed`, `cmp`, `diff`, `rm`, `touch`.

### Integration role
Standard e2fsprogs test harness pattern:
1. Build output log.
2. Normalize volatile text.
3. Compare with expected fixture.
4. Emit `ok` marker or `.failed` diff artifact.

### Risks
- Exact-output matching can fail on benign upstream message changes.
- Hidden dependency on filter behavior in `filter.sed`.
- Assumes harness exports required variables and uses compatible shell tools.

### Study notes
The command forces Linux invocation (`-o Linux`) while `MKE2FS_OPTS` contains `-o hurd`; this is intentional test pressure on option interactions and overhead logic, not a generic mkfs flow.

