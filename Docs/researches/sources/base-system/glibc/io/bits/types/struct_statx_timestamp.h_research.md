# Research: sources/base-system/glibc/io/bits/types/struct_statx_timestamp.h

Source group: `group-002353-717b7f9da562`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/io/bits/types/struct_statx.h`

**Purpose**
Defines glibc’s generic userspace layout for `struct statx`, the result buffer used by `statx(2)` via `<sys/stat.h>`. It mirrors kernel-provided file metadata and leaves room for forward-compatible extension.

**Important symbols / configuration**
- Include discipline:
  - Requires `_SYS_STAT_H`; hard-errors on direct include.
  - Guard macro: `__statx_defined`.
- Key metadata fields:
  - Validity/control: `stx_mask`, `stx_attributes`, `stx_attributes_mask`.
  - Identity/ownership: `stx_ino`, `stx_uid`, `stx_gid`, `stx_mode`, `stx_nlink`.
  - Size/storage: `stx_size`, `stx_blocks`, `stx_blksize`.
  - Time fields: `stx_atime`, `stx_btime`, `stx_ctime`, `stx_mtime` (`struct statx_timestamp`).
  - Device/mount topology: `stx_rdev_*`, `stx_dev_*`, `stx_mnt_id`, `stx_subvol`.
  - Direct I/O / atomic write capability fields: `stx_dio_*`, `stx_atomic_write_*`.
- Forward-compat padding:
  - `__statx_pad*` fields plus comment warning that kernel may add fields.

**Dependencies**
- Relies on glibc internal fixed-width typedefs (`__uint32_t`, `__uint64_t`, etc.).
- Depends on `struct statx_timestamp` definition.
- Public entry path is `<sys/stat.h>` (not this bits header directly).

**Integration role**
This is an ABI-facing data contract between glibc callers and kernel `statx`. Other libc and application code should treat `stx_mask` as authoritative for which fields are meaningful.

**Risks**
- Persisting raw `struct statx` binaries (or assuming fixed full-field validity) is fragile across kernel/libc evolution.
- Ignoring `stx_mask` can cause misinterpretation of unsupported/unfilled fields.
- Re-declaring this struct outside libc headers risks ABI/layout mismatch.

**Study notes**
- Read alongside `<sys/stat.h>` constants for mask bits/flags to understand field validity semantics.
- Compare with Linux UAPI `statx` to track newly surfaced capability fields (DIO/atomic write/mount/subvolume metadata).

---

### FILE: `sources/base-system/glibc/io/bits/types/struct_statx_timestamp.h`

**Purpose**
Defines `struct statx_timestamp`, the timestamp sub-structure embedded in `struct statx` for high-resolution file times.

**Important symbols / configuration**
- Include discipline:
  - Requires `_SYS_STAT_H`; hard-errors on direct include.
  - Guard macro: `__statx_timestamp_defined`.
- Fields:
  - `tv_sec` (`__int64_t`): seconds component.
  - `tv_nsec` (`__uint32_t`): nanoseconds component.
  - `__statx_timestamp_pad1[1]`: alignment/reserved padding.

**Dependencies**
- Uses glibc internal integer typedefs.
- Included through `<sys/stat.h>` and consumed by `struct statx`.

**Integration role**
Provides stable per-timestamp layout for access/creation/status-change/modify times in `statx`, with explicit nanosecond granularity.

**Risks**
- Treating padding as meaningful data is incorrect.
- Assuming semantic parity with other timestamp structs (`timespec`, legacy `stat` fields) without checking conversion/validity context can cause bugs.

**Study notes**
- Focus on how `statx` validity masks gate interpretation of each timestamp field.
- Keep ABI perspective: this is layout-critical interop, not an extensible app-owned model.

