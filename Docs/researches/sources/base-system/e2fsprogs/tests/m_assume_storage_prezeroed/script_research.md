# Research: sources/base-system/e2fsprogs/tests/m_assume_storage_prezeroed/script

Source group: `group-001867-8286c018ee40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/m_assume_storage_prezeroed/expect`

**Purpose**
- Golden output for the test case validating `mke2fs -E assume_storage_prezeroed=1` write behavior.

**Important values**
- Line 1: `> 10000`  
  - Expected marker for the non-`assume_storage_prezeroed` run (script emits this sentinel when allocated blocks exceed 10,000).
- Line 2: `224`  
  - Expected allocated block count (`stat -c %b`) for the `assume_storage_prezeroed=1` run.

**Integration role**
- Compared against runtime output via `cmp -s $OUT $EXP`; mismatch fails the test.

**Risks / notes**
- Tight coupling to `stat %b` semantics (512-byte block units) and filesystem behavior.
- Threshold format (`> 10000`) is a deliberate abstraction to avoid exact-value brittleness for the first run.

**Study notes**
- This file encodes the core assertion: prezeroed mode should dramatically reduce backing-file block allocation.

---

### FILE: `sources/base-system/e2fsprogs/tests/m_assume_storage_prezeroed/script`

**Purpose**
- End-to-end test that ext4 metadata initialization on sparse backing storage allocates far fewer blocks when `assume_storage_prezeroed=1` is enabled.

**Important symbols / configuration**
- `test_description`: human-readable test name.
- `FILE_SIZE=16M`: size of sparse test images.
- `LOG`, `OUT`, `EXP`: log/output/expected paths.
- `TMPFILE.1`, `TMPFILE.2`: two sparse image files.
- `LOOP1`, `LOOP2`: loop devices with `--sector-size 4096`.
- `MKE2FS`: externally provided formatter command.
- Output logic:
  - First run (`mke2fs ... $LOOP1`): write `> 10000` if `%b` exceeds threshold, else actual count.
  - Second run (`mke2fs ... -E assume_storage_prezeroed=1 $LOOP2`): write exact `%b`.

**Dependencies**
- Must run as root (`id -u == 0`).
- Requires `losetup`.
- Requires functioning loop devices and `mke2fs`.
- Uses core tools: `dd`, `sync`, `stat`, `cmp`, `diff`, `rm`.

**Integration role**
- Fits e2fsprogs shell-test harness conventions (`$test_name`, `$test_dir`, `.ok/.failed` markers).
- Produces deterministic pass/fail artifact and attaches log+diff on failure.

**Risks**
- Environment sensitivity: kernel/loop implementation or filesystem behavior changes can alter block counts.
- Hard-coded expected `224` may become fragile across platform differences.
- Minor message bug: uses `$DESCRIPTION` (undefined) in skip paths instead of `$test_description`.
- Cleanup mostly handled, but abrupt termination before `losetup -d` could leave loop devices attached.

**Study notes**
- The test probes lazy-zeroing/metadata initialization cost indirectly by measuring host file block allocation.
- Using sparse files + `%b` makes storage side effects visible without mounting filesystems.

