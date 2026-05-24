# Research: sources/base-system/e2fsprogs/tests/r_fixup_lastbg/expect

Source group: `group-001915-d785b388f990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/r_fixup_lastbg/expect`

**Purpose**
- Golden output for the `r_fixup_lastbg` regression test.
- Verifies filesystem metadata state before/after a small grow (`20000 -> 20004` 1k blocks) while still inside the last block group.

**Important Symbols / Configuration**
- Captures `mke2fs`, `dumpe2fs` group dump snippets, `resize2fs` progress, and final `e2fsck` pass output.
- Key expected metadata transitions for **Group 2**:
  - Initially includes `[INODE_UNINIT, ITABLE_ZEROED]`.
  - After debugfs edits, flags display without those markers.
  - After resize, group range changes to `16385-20003`, free blocks increase to `3619`, and flags include `[INODE_UNINIT]`.
- Final consistency check line: `test.img: 11/1248 files ... 1517/20004 blocks`.

**Dependencies**
- Indirectly depends on deterministic output formatting from `mke2fs`, `dumpe2fs`, `resize2fs`, `e2fsck`, and the test output filter step in script.

**Integration Role**
- Acts as the oracle for `cmp -s` in the test harness; any divergence marks failure and emits a unified diff.

**Risks**
- Brittle against benign output changes (tool version text/progress formatting).
- Hard-coded expected values (checksums/flags/counts) can fail if upstream behavior legitimately changes.

**Study Notes**
- This file encodes the intended “fixup last block group on in-group expansion” behavior.
- Most meaningful assertions are group flags, block range extension, and clean `e2fsck` completion.

---

## FILE: `sources/base-system/e2fsprogs/tests/r_fixup_lastbg/script`

**Purpose**
- Reproduces and validates a specific resize edge case: expanding an ext4 filesystem within the current last block group and confirming bg descriptor fixups remain consistent.

**Important Symbols / Configuration**
- `test_description`: `"fix up last bg when expanding within the last bg"`.
- Tool gates: skips if `resize2fs` or `debugfs` binaries are unavailable.
- Core variables:
  - `EXP=$test_dir/expect`, `OUT=$test_name.log`
  - `E2FSCK=../e2fsck/e2fsck` (local build path)
- Filesystem setup:
  - `mke2fs` with `-T ext4 -o Linux -b 1024 -F -U <fixed-uuid> ... 20000`
- Metadata manipulation via `debugfs`:
  - `set_bg 2 itable_unused 0`
  - `set_bg 2 flags 0`
  - `set_bg 2 checksum 0xd318`
- Resize operation:
  - `resize2fs -f -p ... 20004`
- Validation flow:
  - `dumpe2fs | grep -A10 '^Group 2:'` snapshots before/after edits and resize
  - `e2fsck -fy` post-check
  - normalize output with `filter.sed`, then `cmp` vs expected.

**Dependencies**
- Runtime tools/env vars: `MKE2FS`, `DUMPE2FS`, `DEBUGFS`, `RESIZE2FS_EXE`, local `e2fsck`, `sed`, `grep`, `cmp`, `diff`.
- Shared test harness variables: `test_name`, `test_dir`, `cmd_dir`, `TMPFILE`.

**Integration Role**
- End-to-end regression test in e2fsprogs test suite, asserting exact text output after controlled metadata mutation and resize.
- Produces `.ok` or `.failed` artifacts for harness consumption.

**Risks**
- High sensitivity to output formatting/version drift due to exact `cmp`.
- Manual `debugfs set_bg` mutations are low-level and checksum-dependent; behavior may vary if descriptor layout rules evolve.
- Commented-out `dd` suggests historical alternative for extending file size; currently relies on `resize2fs -f` handling.

**Study Notes**
- Test intentionally creates a “non-default” last-group descriptor state before growth, then checks resize fixup path.
- Determinism is improved by fixed UUID and output filtering, but still text-fragile by design.

