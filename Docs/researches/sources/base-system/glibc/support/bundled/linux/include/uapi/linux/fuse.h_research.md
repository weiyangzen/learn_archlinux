# Research: sources/base-system/glibc/support/bundled/linux/include/uapi/linux/fuse.h

Source group: `group-002620-878428a3ee1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/support/bundled/linux/include/uapi/linux/fuse.h`

**Purpose**
Defines the Linux UAPI wire protocol for FUSE/CUSE: version constants, opcodes, feature flags, request/response headers, and all core on-wire structs used between kernel and userspace daemon.

**Important symbols / configuration**
- Protocol versioning:
  - `FUSE_KERNEL_VERSION` = `7`
  - `FUSE_KERNEL_MINOR_VERSION` = `45`
  - Changelog documents incremental ABI additions through 7.45.
- Core identity/constants:
  - `FUSE_ROOT_ID`, `FUSE_MIN_READ_BUFFER`, `FUSE_UNIQUE_RESEND`, `FUSE_INVALID_UIDGID`.
- Capability negotiation (INIT):
  - `FUSE_*` feature flags (`FUSE_ASYNC_READ`, `FUSE_WRITEBACK_CACHE`, `FUSE_INIT_EXT`, `FUSE_OVER_IO_URING`, `FUSE_REQUEST_TIMEOUT`, etc.).
  - Split across `flags`/`flags2` (`bits 32..63` shifted into `flags2`).
- Operation and notification enums:
  - `enum fuse_opcode` (lookup/read/write/ioctl/statx/copy_file_range/mapping/tmpfile/etc.).
  - `enum fuse_notify_code` (invalidate/store/retrieve/delete/resend/prune).
- ABI-critical struct families:
  - Metadata/stat: `fuse_attr`, `fuse_statx`, `fuse_kstatfs`.
  - Transport headers: `fuse_in_header`, `fuse_out_header`, extensions (`total_extlen`, `fuse_ext_header`).
  - Per-op payloads: `fuse_*_in/out` request and reply structs.
  - Dir record layout macros: `FUSE_REC_ALIGN`, `FUSE_DIRENT_SIZE`, `FUSE_DIRENTPLUS_SIZE`.
  - io_uring-specific structs: `fuse_uring_req_header`, `fuse_uring_cmd_req`, `enum fuse_uring_cmd`.
- Compatibility/legacy markers:
  - `FUSE_COMPAT_*_SIZE` constants and obsolete aliases (`FUSE_DIRECT_IO_RELAX`, `FUSE_WRITE_KILL_PRIV`).

**Dependencies**
- Includes `<linux/types.h>` under `__KERNEL__`, otherwise `<stdint.h>`.
- Uses kernel ioctl encoding macros (`_IOR`, `_IOW`, `_IO`) and `PAGE_SIZE` assumptions for some definitions.
- Relies on ABI-stable integer widths (`uint32_t`, `uint64_t`, etc.) and strict structure layout.

**Integration role**
- Acts as the contract boundary between kernel FUSE driver and userspace filesystem implementation.
- Shared by components that need to serialize/deserialize FUSE messages exactly as kernel expects.
- Also includes CUSE and newer io_uring path definitions, so one header covers multiple transport/control paths.

**Risks / pitfalls**
- ABI fragility: reordering/changing struct fields breaks wire compatibility.
- Flag handling errors: incorrect `flags` vs `flags2` treatment can silently disable features.
- 32/64-bit compatibility and alignment requirements are explicit; padding mistakes cause parse failures.
- Version negotiation must follow stated fallback behavior; otherwise INIT mismatch loops/failures.
- Obsolete aliases may hide semantic drift if used without checking newer flag definitions.

**Study notes**
- Read this header as a protocol spec, not just declarations.
- Track evolution by changelog + newly added structs/flags per minor revision.
- Focus first on:
  1. `fuse_init_in/out` negotiation.
  2. `fuse_in_header`/`fuse_out_header` framing.
  3. High-traffic ops (`LOOKUP`, `GETATTR`, `OPEN`, `READ`, `WRITE`, `RELEASE`).
  4. Cache/consistency controls (`AUTO_INVAL`, `EXPLICIT_INVAL`, notify messages).
- For modern kernels/userspace, pay extra attention to `STATX`, `COPY_FILE_RANGE_64`, IDMAP, security context extensions, and io_uring structs.

