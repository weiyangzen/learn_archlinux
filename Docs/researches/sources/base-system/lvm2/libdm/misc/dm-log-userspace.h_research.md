# Research: sources/base-system/lvm2/libdm/misc/dm-log-userspace.h

Source group: `group-003846-938203a6c4ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/lvm2/libdm/misc/dm-ioctl.h`

**Purpose**
Defines the userspace/kernel ioctl ABI for Linux device-mapper control (`/dev/mapper/control`), including command IDs, payload structs, versioning, and behavior flags.

**Important symbols/configuration**
- Core limits: `DM_MAX_TYPE_NAME`, `DM_NAME_LEN`, `DM_UUID_LEN`.
- ABI header: `struct dm_ioctl` with `version`, `data_size`, `data_start`, `flags`, `event_nr`, `dev`, `name`, `uuid`.
- Table/payload structs: `dm_target_spec`, `dm_target_deps`, `dm_name_list`, `dm_target_versions`, `dm_target_msg`.
- Command enum and ioctl macros: `DM_VERSION_CMD`..`DM_GET_TARGET_VERSION_CMD`, mapped via `_IOWR(DM_IOCTL, ...)`.
- ABI version constants: `DM_VERSION_MAJOR 4`, `MINOR 45`, `PATCHLEVEL 0`.
- Flags encode control/status semantics (`DM_SUSPEND_FLAG`, `DM_NOFLUSH_FLAG`, `DM_BUFFER_FULL_FLAG`, `DM_DEFERRED_REMOVE`, `DM_SECURE_DATA_FLAG`, etc.).

**Dependencies**
- `stdint.h`; Linux types under `__linux__`.
- Uses `_IOWR`/ioctl machinery expected from kernel headers in including translation units.

**Integration role**
This is the canonical contract consumed by libdevmapper and DM-aware tools to create/remove devices, load/swap tables, query status/deps, send target messages, and synchronize with kernel events/uevents.

**Risks**
- ABI fragility: field offsets/alignment and `data_start`/`next` semantics must be exact.
- Variable-length payload walking (`name[0]`/`data[7]` patterns) is error-prone.
- Flag misuse can alter I/O semantics materially (`NOFLUSH`, deferred remove, inactive-table query).
- Kernel/userspace version mismatch can produce partial behavior; caller must inspect returned `version`/flags.

**Study notes**
Track command lifecycle around active/inactive tables and suspend/resume; most higher-level DM operations reduce to these primitives plus careful flag choreography.

---

## `sources/base-system/lvm2/libdm/misc/dm-log-userspace.h`

**Purpose**
Defines request protocol between kernel DM dirty-log component and userspace log daemon over netlink/connector for mirrored/cluster log operations.

**Important symbols/configuration**
- Request opcodes: `DM_ULOG_CTR`..`DM_ULOG_IS_REMOTE_RECOVERING` map to dirty-log API callbacks.
- Type extraction/versioning: `DM_ULOG_REQUEST_MASK`, `DM_ULOG_REQUEST_TYPE()`, `DM_ULOG_REQUEST_VERSION` (currently 2).
- Message envelope: `struct dm_ulog_request` with `luid`, `uuid`, `version`, `error`, `seq`, `request_type`, `data_size`, flexible `data[]`.
- Extensive per-op payload contracts (input/output and expected `data_size` handling) are documented inline.

**Dependencies**
- `inttypes.h`.
- Includes `libdm/misc/dm-ioctl.h` for `DM_UUID_LEN`.

**Integration role**
Acts as a strict IPC schema for userspace logging plugins/daemons, letting kernel DM outsource dirty-log state decisions and persistence while preserving callback semantics.

**Risks**
- Protocol correctness depends on exact payload shape and sizes per opcode.
- Mixed-width integer payloads (`uint64_t` + `int64_t`) can break on careless casting/packing.
- `request_type` future bits are reserved; consumers must mask with `DM_ULOG_REQUEST_TYPE`.
- `uuid` + `luid` identity handling is subtle during table swaps.

**Study notes**
Read this as an RPC spec: each `DM_ULOG_*` entry is a method contract (args, return payload, error/data_size obligations).

---

## `sources/base-system/lvm2/libdm/misc/dm-logging.h`

**Purpose**
Provides lightweight logging macros that attach file/line/errno/class metadata and route through libdm’s logging callback.

**Important symbols/configuration**
- External function pointer: `dm_log_with_errno`.
- Macros: `LOG_MESG`, `LOG_LINE`, `LOG_LINE_WITH_ERRNO`, `LOG_LINE_WITH_CLASS`.

**Dependencies**
- `libdm/libdevmapper.h` for `dm_log_with_errno_fn`.
- `lib/log/log.h` for log levels/classes/macros used downstream.

**Integration role**
Common logging shim used across libdm code to standardize message formatting/context without duplicating call-site boilerplate.

**Risks**
- Relies on proper initialization of `dm_log_with_errno`; null/misconfigured callback could drop logs.
- Variadic macro misuse can hide format/argument issues if compiler checks are weak.

**Study notes**
This header is intentionally thin; behavior is mostly defined by callback wiring and `lib/log/log.h` policy.

---

## `sources/base-system/lvm2/libdm/misc/dmlib.h`

**Purpose**
“Include-first” internal libdm header that centralizes symbol export/versioning macros and common foundational includes.

**Important symbols/configuration**
- GNU symbol-versioning helpers:
- `DM_EXPORT_NEW_SYMBOL(rettype, func, ver)` for default/current symbol version.
- `DM_EXPORT_SYMBOL(func, ver)` for compatibility aliases.
- `DM_EXPORT_SYMBOL_BASE(func)` for legacy base exports only.
- Dual implementation paths:
- Attribute-based `__symver__` when available.
- Fallback `.symver` inline assembly.
- Non-`GNU_SYMVER` fallback degrades to plain declarations.

**Dependencies**
- `libdm/libdevmapper.h`
- `libdm/dm-tools/util.h`
- `libdm/misc/dm-logging.h`
- `<unistd.h>`

**Integration role**
Controls ABI evolution of libdevmapper symbols while keeping source compatibility paths in one place; every library source including this first inherits consistent export/logging/tooling context.

**Risks**
- Incorrect macro use can silently break ABI/version maps.
- Compatibility symbols require non-static prototypes and naming discipline (`_v1_02_XXX` pattern).
- Compiler/toolchain differences around `symver` support can change behavior.

**Study notes**
Key for maintainers doing API changes: this is where to enforce symbol-version policy, not ad hoc in each C file.

---

## `sources/base-system/lvm2/libdm/misc/kdev_t.h`

**Purpose**
Provides local macros to encode/decode Linux device numbers (`major`, `minor`, `mkdev`) using kernel-style bit layout.

**Important symbols/configuration**
- `MAJOR(dev)`, `MINOR(dev)`, `MKDEV(ma,mi)` with explicit bit masks/shifts.

**Dependencies**
- Assumes `dev_t` is visible from includer context.

**Integration role**
Utility compatibility layer for code paths needing stable major/minor extraction/assembly without relying on libc macro variants.

**Risks**
- Hardcoded bit layout assumptions; portability is limited to expected Linux encoding.
- Macro argument side effects possible if non-trivial expressions are passed.

**Study notes**
Small but low-level: verify consistency with target kernel/libc dev-number scheme when porting or refactoring.

