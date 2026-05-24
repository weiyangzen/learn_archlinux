# Research: sources/virtualization-containers/qemu/fsdev/qemu-fsdev-throttle.h

Source group: `group-036192-a556ee23c1fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/fsdev/9p-iov-marshal.c`
- **Purpose:** Implements scatter/gather (`iovec`) marshalling/unmarshalling for 9P protocol fields, including primitive types and composite 9P structs.
- **Important symbols/config:** `v9fs_packunpack()`, `v9fs_pack()`, `v9fs_unpack()`, `v9fs_iov_vunmarshal()`, `v9fs_iov_vmarshal()`; format chars: `b/w/d/q/s/Q/S/I/A`; `bswap` controls little-endian conversion.
- **Dependencies:** GLib allocation/assert (`g_malloc`, `g_assert_not_reached`), byte-swap helpers (`leXX_to_cpu`, `cpu_to_leXX`), data types from `9p-marshal.h`.
- **Integration role:** Core serializer used by 9P request/response paths to read/write protocol payloads from/to fragmented buffers.
- **Risks:** Varargs + format-string mismatch can corrupt memory; `s` allocates based on untrusted length field; partial-copy returns `-ENOBUFS`; ownership of allocated `V9fsString.data` must be freed by caller path.
- **Study notes:** `offset` is advanced cumulatively per field; composite formats recurse into `v9fs_iov_{un,}marshal`, so field order must exactly match wire protocol.

## FILE: `sources/virtualization-containers/qemu/fsdev/9p-iov-marshal.h`
- **Purpose:** Public API for iovec-based 9P marshalling helpers.
- **Important symbols/config:** Declares fixed and `va_list` variants of marshal/unmarshal plus `v9fs_pack`.
- **Dependencies:** Includes `9p-marshal.h` for 9P struct types used by format handlers.
- **Integration role:** Shared header consumed by fsdev/9P implementation units needing wire encoding/decoding.
- **Risks:** API is type-unsafe by design (varargs); correctness depends on strict caller discipline.
- **Study notes:** `v` variants are useful for wrapper functions and forwarding pre-built varargs.

## FILE: `sources/virtualization-containers/qemu/fsdev/9p-marshal.c`
- **Purpose:** Implements shared 9P string utilities and array-type glue.
- **Important symbols/config:** `P9ARRAY_DEFINE_TYPE(V9fsString, v9fs_string_free)`, `v9fs_string_free`, `v9fs_string_sprintf`, `v9fs_string_copy`.
- **Dependencies:** GLib (`g_free`, `g_vasprintf`), macro framework from `p9array.h`.
- **Integration role:** Provides lifecycle helpers for `V9fsString` values used heavily in marshal/unmarshal and stat structures.
- **Risks:** `v9fs_string_sprintf` stores `g_vasprintf` return into `uint16_t size` (possible truncation for very long strings); assumes NUL-terminated source in `v9fs_string_copy`.
- **Study notes:** `v9fs_string_copy` is deep-copy via formatting path, not raw byte-copy by size.

## FILE: `sources/virtualization-containers/qemu/fsdev/9p-marshal.h`
- **Purpose:** Defines core 9P data model structs used by serializer code.
- **Important symbols/config:** `V9fsString`, `V9fsQID`, `V9fsStat`, `V9fsIattr`, `V9fsStatDotl`; `v9fs_string_init/free/sprintf/copy`; `P9ARRAY_DECLARE_TYPE(V9fsString)`.
- **Dependencies:** `p9array.h` macro system; standard fixed-width integer types from QEMU include chain.
- **Integration role:** Canonical shared type contract between fsdev backends and protocol marshaler.
- **Risks:** Struct field widths must remain protocol-accurate; changing signedness/size breaks wire compatibility.
- **Study notes:** `V9fsStat` includes 9p2000.u extension fields (`extension`, `n_uid`, `n_gid`, `n_muid`).

## FILE: `sources/virtualization-containers/qemu/fsdev/file-op-9p.h`
- **Purpose:** Declares fsdev backend interface and common runtime/context structures for 9P file operations.
- **Important symbols/config:** `FsCred`, `FsContext`, `V9fsPath`, `FsDriverEntry`, `FileOperations` vtable, export/security flags (`V9FS_SM_*`, `V9FS_RDONLY`, throttling-related bits).
- **Dependencies:** Platform headers (`statfs` variants), throttle type (`FsThrottle`), `p9array.h`, QEMU option/error types through included headers.
- **Integration role:** Main abstraction boundary between generic 9P server logic and concrete filesystem drivers (`local`, `synth`, etc.).
- **Risks:** Large vtable requires backend completeness/consistency; flag combinations can create subtle security/behavior differences; platform `#ifdef` paths may diverge.
- **Study notes:** `V9FS_SEC_MASK` isolates security-model bits; `has_valid_file_handle` allows backend-specific fid validity checks.

## FILE: `sources/virtualization-containers/qemu/fsdev/meson.build`
- **Purpose:** Build wiring for fsdev sources.
- **Important symbols/config:** `fsdev_ss` source set; conditional add for `CONFIG_FSDEV_9P`; host OS gate (`linux/darwin/freebsd`) for `system_ss`; always adds dummy impl to `stub_ss`.
- **Dependencies:** Meson source-set mechanism and QEMU config options.
- **Integration role:** Controls whether real fsdev code or stub paths are linked by target/configuration.
- **Risks:** Misconfigured `CONFIG_FSDEV_9P` or host_os gating can silently drop functional fsdev code.
- **Study notes:** `qemu-fsdev-opts.c` and throttle code are always in `fsdev_ss`; marshal files only when 9P enabled.

## FILE: `sources/virtualization-containers/qemu/fsdev/p9array.h`
- **Purpose:** Macro framework for typed arrays with deep auto-free semantics using GCC cleanup attribute.
- **Important symbols/config:** `P9ARRAY_DECLARE_TYPE`, `P9ARRAY_DEFINE_TYPE`, `P9ARRAY_REF`, `P9ARRAY_NEW`.
- **Dependencies:** GLib allocation (`g_malloc0`, `g_free`), `offsetof`, compiler extensions (`__cleanup__`, `typeof`, `__builtin_types_compatible_p`), `QEMU_BUILD_BUG_MSG`.
- **Integration role:** Reusable memory-management utility for 9P structs containing owned heap members (e.g., `V9fsString`, `V9fsPath` arrays).
- **Risks:** Relies on non-portable compiler extensions; cleanup callbacks must be correct or deep free becomes unsafe.
- **Study notes:** `P9ARRAY_NEW` enforces scalar type match at compile time; free path reconstructs container from first-element pointer arithmetic.

## FILE: `sources/virtualization-containers/qemu/fsdev/qemu-fsdev-dummy.c`
- **Purpose:** Stub implementation of fsdev registration API for builds without active fsdev support.
- **Important symbols/config:** `qemu_fsdev_add()` returns success (`0`) unconditionally.
- **Dependencies:** `qemu-fsdev.h`, config-file include chain.
- **Integration role:** Provides linkable symbol in stub builds (`stub_ss`) so callers compile/run without real fsdev backend.
- **Risks:** Silent no-op behavior may hide configuration issues if mistakenly linked in functional environments.
- **Study notes:** Presence is controlled by build system, not runtime detection in this file.

## FILE: `sources/virtualization-containers/qemu/fsdev/qemu-fsdev-opts.c`
- **Purpose:** Registers QEMU command-line/config option schemas for `-fsdev` and `-virtfs`.
- **Important symbols/config:** `qemu_fsdev_opts`, `qemu_virtfs_opts`, `THROTTLE_OPTS`, `opts_init(fsdev_register_config)`.
- **Dependencies:** QEMU opts framework (`QemuOptsList`, `qemu_add_opts`), module init macro, throttle option macro definitions.
- **Integration role:** Front door for user configuration parsing before `qemu_fsdev_add` validation/instantiation.
- **Risks:** Schema drift vs backend validation can cause confusing user errors; `virtfs` list lacks `THROTTLE_OPTS` macro inclusion unlike `fsdev`.
- **Study notes:** Both option sets use implied `fsdriver`; `virtfs` additionally defines `mount_tag`.

## FILE: `sources/virtualization-containers/qemu/fsdev/qemu-fsdev-throttle.c`
- **Purpose:** Implements per-fsdev I/O throttling setup and coroutine-based request pacing.
- **Important symbols/config:** `fsdev_throttle_parse_opts`, `fsdev_throttle_init`, `fsdev_co_throttle_request`, `fsdev_throttle_cleanup`; timer callbacks feed `CoQueue`.
- **Dependencies:** QEMU throttle subsystem (`ThrottleConfig/State/Timers`), coroutine queues, `iov_size`, main-loop AIO context.
- **Integration role:** Optional middleware used by fs backends to enforce configured bps/iops limits on read/write requests.
- **Risks:** Incorrect call ordering (request before init) could misbehave; fairness depends on queue/timer behavior; throttling disabled path bypasses all controls.
- **Study notes:** `parse_opts` initializes all avg/max/burst/iops-size fields then validates via `throttle_is_valid`.

## FILE: `sources/virtualization-containers/qemu/fsdev/qemu-fsdev-throttle.h`
- **Purpose:** Declares fsdev throttling state container and API.
- **Important symbols/config:** `FsThrottle` struct (`ts`, `tt`, `cfg`, `throttled_reqs[THROTTLE_MAX]`) and four lifecycle/request functions.
- **Dependencies:** `qemu/coroutine.h`, `qemu/throttle.h`.
- **Integration role:** Shared contract between generic fsdev config parsing and backend operation code that applies throttling.
- **Risks:** Callers must honor coroutine context for `fsdev_co_throttle_request`.
- **Study notes:** Struct stores both configuration and runtime scheduling state, so it should be initialized/cleaned as a unit.

## FILE: `sources/virtualization-containers/qemu/fsdev/qemu-fsdev.c`
- **Purpose:** Implements fsdev driver registry and runtime creation of configured fsdev entries.
- **Important symbols/config:** `FsDriverTable FsDrivers[]` (currently `local`, `synth`), `validate_opt`, `qemu_fsdev_add`, `get_fsdev_fsentry`; global `fsdriver_entries` queue.
- **Dependencies:** QEMU opts/error/reporting APIs, queue macros, driver vtables (`local_ops`, `synth_ops`), flags from `file-op-9p.h`.
- **Integration role:** Central dispatcher from parsed config to concrete backend entry object consumed by 9P server components.
- **Risks:** Global mutable list implies lifecycle/order sensitivity; option whitelist per driver must stay aligned with parser/backend expectations; partial allocation cleanup handled but only for local scope.
- **Study notes:** `readonly` flag explicitly toggles `V9FS_RDONLY`; backend-specific `parse_opts` is invoked after generic validation.

## FILE: `sources/virtualization-containers/qemu/fsdev/qemu-fsdev.h`
- **Purpose:** Public fsdev entry-point header for adding/retrieving fsdev definitions and exposing known backend ops.
- **Important symbols/config:** `qemu_fsdev_add`, `get_fsdev_fsentry`, extern `local_ops`, `synth_ops`.
- **Dependencies:** `file-op-9p.h` for shared types.
- **Integration role:** Thin API boundary used by other QEMU subsystems to register fsdev config and resolve fsdev IDs.
- **Risks:** Extern backend ops require link-time availability consistent with build config.
- **Study notes:** Header intentionally stays minimal; most policy/validation lives in `qemu-fsdev.c`.

