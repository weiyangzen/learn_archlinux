# Research: sources/base-system/e2fsprogs/tests/m_rootpaxtar/mkpaxtar.pl

Source group: `group-001896-72188c463fde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/m_rootpaxtar/expect`

**Purpose**
- Golden expected output for the `m_rootpaxtar` test after normalization.
- Verifies that importing a pax tar stream into a new ext4 image preserves a `security.capability` xattr on `/file`.

**Important symbols/configuration**
- Ext4 feature set expectation includes `metadata_csum`, `64bit`, `extent`, `extra_isize`, journal, etc.
- Explicit xattr payload check appears twice (`stat /file` and `ea_list /file`).
- `Inode: III` is a normalized placeholder (real inode number is masked by sed).

**Dependencies**
- Output shape depends on `dumpe2fs`, `debugfs`, and `e2fsck` textual formats.
- Assumes upstream filters removed volatile fields (timestamps/checksums/path-specific values).

**Integration role**
- Final oracle used by `cmp` in the shell test; any mismatch fails test and writes `.failed` diff.

**Risks**
- High brittleness to tool output wording/order changes across e2fsprogs versions.
- Feature-list drift (new default ext4 features) can invalidate expected text.
- Relies on consistent rendering of xattr bytes and fsck summary lines.

**Study notes**
- Treat this as a snapshot contract, not a semantic parser.
- If failures occur, inspect normalization scripts before updating this file.

---

## `sources/base-system/e2fsprogs/tests/m_rootpaxtar/mkpaxtar.pl`

**Purpose**
- Generates a minimal tar archive on stdout containing:
  - `./PaxHeaders/file` pax extended header (`type 'x'`) with capability xattr metadata.
  - `file` regular empty file (`type 0`).
- Intended as input stream for `mke2fs -d -`.

**Important symbols/configuration**
- `@entries`: test fixture definition (name, mode, type, content).
- PAX content encodes `SCHILY.xattr.security.capability` with 20-byte value.
- Header packing format matches 512-byte ustar header layout.
- Checksum insertion: `substr($entry, 148, 7) = sprintf("%06o\0", ...)`.
- Archive termination: two zero blocks + padding to 20 blocks (10240 bytes record boundary).

**Dependencies**
- Perl runtime.
- Tar format assumptions from GNU tar docs (not invoking tar binary).

**Integration role**
- Deterministically synthesizes the archive consumed by `mke2fs`; avoids external tar/libarchive variability in fixture creation.

**Risks**
- Hand-built tar headers are easy to break if field sizes/types are changed.
- PAX record length prefix (`57 ...`) is hardcoded; any payload edit requires recomputing length.
- Uses SCHILY namespace behavior expected by libarchive import path.

**Study notes**
- This file is the core semantic input of the test: xattr provenance starts here.
- If xattr import breaks, verify pax record bytes first.

---

## `sources/base-system/e2fsprogs/tests/m_rootpaxtar/output.sed`

**Purpose**
- Post-processes raw test logs to remove nondeterministic values so comparison with `expect` is stable.

**Important symbols/configuration**
- First two regexes normalize variable numeric status lines into `X ... AAA-BBB ...` / `Y ... AAA ...` forms.
- `s/Mode:.*$//g` strips mode display tail.
- `s/User:.*Size:/Size:/g` removes user field noise.
- `s/^Inode: [0-9]*/Inode: III/g` canonicalizes inode number.

**Dependencies**
- GNU/POSIX sed regex behavior and capture groups.
- Works in combination with shared `filter.sed` invoked by the test script.

**Integration role**
- Critical stabilization layer between tool outputs and static `expect`.

**Risks**
- Overly specific patterns may miss new output variants.
- Overly broad replacements can hide real regressions.
- Coupled to exact spacing conventions in tool output.

**Study notes**
- When porting across platforms/toolchains, this is a likely failure point.
- Keep normalization minimal enough to preserve security-capability signal.

---

## `sources/base-system/e2fsprogs/tests/m_rootpaxtar/script`

**Purpose**
- End-to-end regression test: build ext4 image from pax tar stream with xattrs, inspect metadata, run fsck, normalize logs, compare to golden output.

**Important symbols/configuration**
- Preconditions:
  - `debugfs` executable must exist.
  - `../lib/config.h` must indicate `HAVE_ARCHIVE_H` (libarchive support).
- Main pipeline:
  - `perl mkpaxtar.pl | mke2fs ... -d - $TMPFILE 16384`
  - Uses ext4 options: `-O metadata_csum,64bit`, `-E lazy_itable_init=1`, block size `1024`.
- Validation steps:
  - `dumpe2fs`
  - `debugfs` commands: `stat /file`, `ea_list /file`
  - `fsck -f -n`
  - normalize via `filter.sed` + `output.sed`, then `cmp -s` vs `expect`.

**Dependencies**
- `perl`, `mke2fs`, `dumpe2fs`, `debugfs`, `e2fsck/fsck`, `grep`, `egrep`, `sed`, `cmp`, `diff`.
- Test harness variables: `DEBUGFS_EXE`, `MKE2FS`, `DUMPE2FS`, `FSCK`, `TMPFILE`, `test_name`, etc.

**Integration role**
- Validates the libarchive-to-ext4 import path for pax xattrs/capabilities in base-system test suite.

**Risks**
- Output-format coupling despite normalization.
- `lazy_itable_init=1` can surface group flags like `INODE_UNINIT`; expected file must match.
- If libarchive capability mapping changes, test fails even when filesystem creation succeeds.

**Study notes**
- Good reference for how e2fsprogs tests construct filesystem images from streamed tar input.
- For debugging failures: inspect raw `$OUT` before sed filters, then compare filtered diff.

