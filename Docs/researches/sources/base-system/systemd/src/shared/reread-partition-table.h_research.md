# Research: sources/base-system/systemd/src/shared/reread-partition-table.h

Source group: `group-008822-526cfb0d7b65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/reboot-util.c`
- **Purpose:** Unified reboot/kexec helpers: reboot with optional argument, detect/execute kexec, kernel image preprocessing (compressed/ZBOOT/UKI), and `/run/nologin` shutdown marker creation.
- **Important symbols/config:** `raw_reboot()`, `RebootFlags` handling in `reboot_with_parameter()`, `/run/systemd/reboot-param`, `shall_restore_state()` (`systemd.restore_state=`), `kexec_maybe_decompress_kernel()`, `create_shutdown_run_nologin_or_warn()`.
- **Dependencies:** syscall/reboot APIs, systemd file/io/log helpers, compression helpers, PE/UKI parser, optional Xen hypercall path (`HAVE_XENCTRL`).
- **Integration role:** Shared utility used by shutdown/reboot paths and likely boot management flows that need safe fallback behavior and kernel format normalization before kexec.
- **Risks:** Multiple platform branches (container/Xen/regular), partial UKI support (`.linux`/`.initrd` only), large payload handling limits, fallback behavior can mask primary-path failures if caller ignores logs.
- **Study notes:** Trace flow in `reboot_with_parameter()` and `kexec_maybe_decompress_kernel()` first; those define most runtime behavior.

## `sources/base-system/systemd/src/shared/reboot-util.h`
- **Purpose:** Public interface for reboot/kexec helpers.
- **Important symbols/config:** `RebootFlags`, `raw_reboot()`, parameter read/write/validate APIs, `kexec_loaded()`, `kexec_maybe_decompress_kernel()`.
- **Dependencies:** Linux reboot headers, shared forward declarations.
- **Integration role:** Contract boundary for consumers in other systemd components.
- **Risks:** Flag semantics must be respected by callers (`REBOOT_FALLBACK` especially).
- **Study notes:** Header comments clarify why `raw_reboot()` exists beyond libc `reboot()`.

## `sources/base-system/systemd/src/shared/recovery-key.c`
- **Purpose:** Generate and normalize modhex recovery keys.
- **Important symbols/config:** `modhex_alphabet`, `decode_modhex_char()`, `normalize_recovery_key()`, `make_recovery_key()`.
- **Dependencies:** allocator helpers, crypto randomness.
- **Integration role:** Security credential UX path (human-typed recovery keys with strict normalization).
- **Risks:** Format-length assumptions are strict; invalid separator positions fail hard; side-channel exposure minimized via `erase_and_freep`.
- **Study notes:** Data model is 32 raw bytes => 64 modhex chars grouped with dashes.

## `sources/base-system/systemd/src/shared/recovery-key.h`
- **Purpose:** Recovery key constants and API declarations.
- **Important symbols/config:** `RECOVERY_KEY_MODHEX_RAW_LENGTH` (32), formatted length macro.
- **Dependencies:** shared forward types.
- **Integration role:** Shared spec for formatting/validation across modules.
- **Risks:** Changing macros breaks compatibility with stored/printed keys.
- **Study notes:** Formatted length includes trailing NUL in macro math.

## `sources/base-system/systemd/src/shared/reread-partition-table.c`
- **Purpose:** Robust partition-table reread/resync logic with optional GPT-aware partition reconciliation.
- **Important symbols/config:** `reread_partition_table_full()`, `fallback_ioctl()` (`BLKRRPART`), `REREADPT_FORCE_UEVENT`, `REREADPT_BSD_LOCK`, libblkid path (`HAVE_BLKID`), partition add/remove/resize helpers.
- **Dependencies:** `sd-device`, blockdev helpers, dynamic libblkid wrappers, uevent triggering.
- **Integration role:** Keeps kernel partition devices aligned with on-disk GPT metadata and emits required uevents for userspace.
- **Risks:** Races with other partition users, lock acquisition failures, partial update handling complexity, fallback path less precise than GPT reconciliation.
- **Study notes:** Main decision tree: lock -> partscan support -> libblkid probe -> GPT-specific reconciliation or BLKRRPART fallback.

## `sources/base-system/systemd/src/shared/reread-partition-table.h`
- **Purpose:** Public flags and entry points for partition table reread.
- **Important symbols/config:** `RereadPartitionTableFlags`, fd-based and device-based APIs.
- **Dependencies:** `sd_device` forward types.
- **Integration role:** Small stable interface over complex implementation.
- **Risks:** Caller choice of flags alters side effects (forced uevents, locking).
- **Study notes:** Use fd variant when caller already owns validated device fd.

## `sources/base-system/systemd/src/shared/resize-fs.c`
- **Purpose:** Online filesystem resize helper for ext4/btrfs/xfs.
- **Important symbols/config:** `resize_fs()`, `minimal_size_by_fs_magic()`, `minimal_size_by_fs_name()`, `fs_can_online_shrink_and_grow()`.
- **Dependencies:** fs-specific ioctl headers, `fstatfs`, type checks.
- **Integration role:** Shared primitive for partition/filesystem growth/shrink workflows.
- **Risks:** FS-specific minimums and rounding behavior; ioctl failure surfaces raw errno; unsupported fs returns `-EOPNOTSUPP`.
- **Study notes:** Only btrfs is marked as online shrink+grow capable.

## `sources/base-system/systemd/src/shared/resize-fs.h`
- **Purpose:** Resize API and filesystem minimum-size constants.
- **Important symbols/config:** `BTRFS_MINIMAL_SIZE`, `XFS_MINIMAL_SIZE`, `EXT4_MINIMAL_SIZE`.
- **Dependencies:** `stat-util` type aliases.
- **Integration role:** Shared policy constants for callers.
- **Risks:** Minimum constants encode kernel/tooling assumptions and may age.
- **Study notes:** Treat constants as conservative guardrails, not exact theoretical minima.

## `sources/base-system/systemd/src/shared/resolve-hook-util.c`
- **Purpose:** Cleanup and JSON dispatch table for resolve hook parameters.
- **Important symbols/config:** `resolve_record_parameters_done()`, `resolve_record_parameters_dispatch_table`.
- **Dependencies:** DNS question object and JSON dispatch framework.
- **Integration role:** Bridges JSON input into internal DNS question structure.
- **Risks:** Mandatory `question` field means malformed hook payloads fail dispatch.
- **Study notes:** Very small but critical for type-safe hook argument parsing.

## `sources/base-system/systemd/src/shared/resolve-hook-util.h`
- **Purpose:** Struct/API declarations for resolve hook parameter handling.
- **Important symbols/config:** `ResolveRecordParameters` with `DnsQuestion*`.
- **Dependencies:** `sd-json`, shared forward DNS type.
- **Integration role:** Shared schema used by hook consumers/producers.
- **Risks:** Ownership lifecycle relies on explicit `*_done()` cleanup.
- **Study notes:** Pair every successful decode with `resolve_record_parameters_done()`.

## `sources/base-system/systemd/src/shared/resolve-util.c`
- **Purpose:** Resolver-related enum parsing/string tables plus DNS server address validation.
- **Important symbols/config:** enum parse macros for `ResolveSupport`, `DnssecMode`, `DnsOverTlsMode`, `DnsCacheMode`; `dns_server_address_valid()`.
- **Dependencies:** config parser macros, in-addr utilities, string-table helpers.
- **Integration role:** Normalizes config text to enums and blocks invalid/self-loop DNS targets.
- **Risks:** Misordered enum/table mappings could silently alter config semantics.
- **Study notes:** `dns_server_address_valid()` explicitly rejects `127.0.0.53`/`127.0.0.54`.

## `sources/base-system/systemd/src/shared/resolve-util.h`
- **Purpose:** Public resolver enums, parser declarations, and resolv.conf path constants.
- **Important symbols/config:** `INADDR_DNS_STUB`, `INADDR_DNS_PROXY_STUB`, `DnssecMode`, `DnsOverTlsMode`, `ResolveSupport`, `PRIVATE_*_RESOLV_CONF`.
- **Dependencies:** forward declarations and config parser prototypes.
- **Integration role:** Shared contract used by resolved-related components and config parsing.
- **Risks:** Enum order is semantically significant in comments; changing it can break logic elsewhere.
- **Study notes:** Comments encode behavior/policy, not just documentation.

## `sources/base-system/systemd/src/shared/resolved-def.h`
- **Purpose:** Bitflag definitions for resolved query input/output semantics and protocol masks.
- **Important symbols/config:** `SD_RESOLVED_*` flags, `SD_RESOLVED_FROM_MASK`, timeout macro.
- **Dependencies:** time utility macros.
- **Integration role:** Canonical flag vocabulary between API clients and resolver internals.
- **Risks:** Input/output flag mixing can cause misuse if consumers do not distinguish directionality.
- **Study notes:** Read alongside any D-Bus or sd-resolve API that consumes/returns these flags.

## `sources/base-system/systemd/src/shared/rm-rf.c`
- **Purpose:** Hardened recursive removal utilities with safety boundaries (filesystem type, root protection, mount/subvolume handling, chmod fallback).
- **Important symbols/config:** `rm_rf_at()`, `rm_rf_children_impl()`, `rm_rf_inner_child()`, `unlinkat_harder()`, `REMOVE_*` behavior enforcement.
- **Dependencies:** btrfs helpers, mountpoint detection, fd/path/stat utilities, logging.
- **Integration role:** Core cleanup primitive used widely for runtime state directories.
- **Risks:** Complex recursion/state machine, permission mutation (`REMOVE_CHMOD`) side effects, destructive potential if flags misused.
- **Study notes:** Safety gates are central: refuses `/`, refuses physical fs unless explicitly allowed.

## `sources/base-system/systemd/src/shared/rm-rf.h`
- **Purpose:** Public remove flags and function declarations.
- **Important symbols/config:** `RemoveFlags` enum (`REMOVE_PHYSICAL`, `REMOVE_SUBVOLUME`, etc.), convenience cleanup wrappers.
- **Dependencies:** shared forward types.
- **Integration role:** Exposes controlled deletion semantics to callers.
- **Risks:** Flag combinations can be invalid (`REMOVE_ONLY_DIRECTORIES|REMOVE_SUBVOLUME`).
- **Study notes:** Cleanup helpers differ in safety level (`rm_rf_safe` vs physical/subvolume variants).

## `sources/base-system/systemd/src/shared/seccomp-util.c`
- **Purpose:** Dynamic libseccomp integration and high-level policy builders for syscall, namespace, architecture, address-family, and privilege-related restrictions.
- **Important symbols/config:** `seccomp_local_archs`, large `syscall_filter_sets` table (`@default`, `@system-service`, etc.), loaders/parsers (`seccomp_load_syscall_filter_set*`, `seccomp_parse_syscall_filter`), targeted hardening helpers (`seccomp_memory_deny_write_execute`, `seccomp_restrict_suid_sgid`, etc.).
- **Dependencies:** libseccomp via dlopen/dlsym, namespace/process/address-family helpers, hashmap/set/strv infrastructure.
- **Integration role:** Central sandbox policy engine used by unit-level hardening features.
- **Risks:** Architecture-specific syscall ABI differences, partial rule-install tolerated on some arches, dynamic library availability, semantic complexity of allow/deny/invert parsing.
- **Study notes:** Start with `seccomp_init_for_arch()` and filter-set expansion rules; then examine specialized helpers.

## `sources/base-system/systemd/src/shared/seccomp-util.h`
- **Purpose:** Seccomp API surface, filter set metadata, parser flags, and architecture iteration macros.
- **Important symbols/config:** `SyscallFilterSet`, `SeccompParseFlags`, `SECCOMP_FOREACH_LOCAL_ARCH`, fatal errno classifier macro.
- **Dependencies:** conditionally includes `<seccomp.h>` and dlsym prototypes.
- **Integration role:** Defines both public-facing helper APIs and internal iteration conventions.
- **Risks:** Build-time `HAVE_SECCOMP` changes available API/behavior significantly.
- **Study notes:** Header cleanly separates seccomp-enabled and stubbed builds.

## `sources/base-system/systemd/src/shared/securebits-util.c`
- **Purpose:** Convert Linux securebits between integer mask and textual representation.
- **Important symbols/config:** `secure_bits_to_strv()`, `secure_bits_to_string_alloc()`, `secure_bits_from_string()`.
- **Dependencies:** word extraction and string vector helpers.
- **Integration role:** User/config-readable mapping for capability/credential hardening settings.
- **Risks:** Parser ignores unknown tokens silently (no explicit error for unrecognized words), which may hide config mistakes.
- **Study notes:** Bit positions are kernel-defined (`SECURE_*`) and mapped by name strings here.

## `sources/base-system/systemd/src/shared/securebits-util.h`
- **Purpose:** Securebits conversion declarations and validity helpers.
- **Important symbols/config:** `secure_bits_is_valid()`, `secure_bits_to_string_alloc_with_check()`.
- **Dependencies:** `<linux/securebits.h>`.
- **Integration role:** Guardrail layer to validate bitmasks before rendering/using.
- **Risks:** Callers bypassing validity checks can propagate invalid masks.
- **Study notes:** Validity check uses `SECURE_ALL_BITS | SECURE_ALL_LOCKS`.

## `sources/base-system/systemd/src/shared/selinux-util.c`
- **Purpose:** SELinux runtime integration: dynamic loading, enable/enforce detection, policy-handle lifecycle, relabel/apply helpers, create-context setup, and SELinux-aware bind wrapper.
- **Important symbols/config:** `dlopen_libselinux()`, `mac_selinux_use()/enforcing()`, `selinux_init()`, `open_label_db()`, `mac_selinux_fix_full()`, `mac_selinux_create_file_prepare_*()`, `mac_selinux_bind()`.
- **Dependencies:** libselinux/libselabel APIs via dlsym, label hooks, fd/path/time/log helpers.
- **Integration role:** Shared MAC abstraction for file/socket labeling across systemd components.
- **Risks:** Lazy init state machine complexity, policy reload synchronization, permissive vs enforcing error behavior (`log_selinux_enforcing_errno` semantics), O_PATH labeling corner cases.
- **Study notes:** Distinguish “SELinux unavailable” (often non-fatal) from “enforcing + operation failed” (fatal).

## `sources/base-system/systemd/src/shared/selinux-util.h`
- **Purpose:** SELinux API declarations, dlsym prototypes, and enforcing-aware logging macro.
- **Important symbols/config:** `log_selinux_enforcing_errno`, creation/cleanup APIs, label query/apply functions.
- **Dependencies:** conditional libselinux headers and cleanup helpers.
- **Integration role:** Central header for consumers needing SELinux-aware behavior without hard link-time dependency.
- **Risks:** Macro-based logging returns different severity/return semantics depending on enforcing mode.
- **Study notes:** Stub behavior in non-SELinux builds is explicit and important for portability.

## `sources/base-system/systemd/src/shared/serialize.c`
- **Purpose:** Generic state serialization/deserialization primitives (key/value text + FD transport) with memfd-backed storage.
- **Important symbols/config:** `serialize_item*`, `serialize_fd*`, `deserialize_*`, pidref/ratelimit/image-policy helpers, `open_serialization_fd/file`, `finish_serialization_*`.
- **Dependencies:** fdset/memfd/fileio/escape/parse utilities, `sd-id128`, `PidRef`, `RateLimit`, `ImagePolicy`.
- **Integration role:** Common persistence/transfer format for daemon state handoff/reexec paths.
- **Risks:** Strict line-length constraints, backward compatibility handling (notably pidref format), malformed input handling varies by function.
- **Study notes:** Format is line-oriented `key=value`, empty line/EOF terminates read loop.

## `sources/base-system/systemd/src/shared/serialize.h`
- **Purpose:** Public serialization/deserialization API declarations.
- **Important symbols/config:** typed serializers for fd/time/id/bool/set/pidref and matching deserializers.
- **Dependencies:** shared forward declarations.
- **Integration role:** Reusable boundary for components persisting transient runtime state.
- **Risks:** Caller must pair FD serialization with `FDSet` management correctly.
- **Study notes:** `serialize_item_tristate()` encodes only non-negative values.

## `sources/base-system/systemd/src/shared/service-util.c`
- **Purpose:** Shared argv/help parsing for systemd service binaries.
- **Important symbols/config:** `service_parse_argv()`, grouped help rendering, common options (`--help`, `--version`, `--bus-introspect=`, `--system/--user`).
- **Dependencies:** option parser framework, help/table utilities, bus introspection and runtime-scope support.
- **Integration role:** Reduces duplicated CLI boilerplate across service executables.
- **Risks:** Feature flags are runtime-guarded; unsupported options intentionally return explicit errors.
- **Study notes:** Return convention: `0` means “handled and exit”, `1` means “continue normal execution”.

## `sources/base-system/systemd/src/shared/service-util.h`
- **Purpose:** Declaration for shared service argv parser.
- **Important symbols/config:** `service_parse_argv(...)`.
- **Dependencies:** forward declarations for bus object/runtime scope types.
- **Integration role:** Minimal API surface for service entrypoints.
- **Risks:** Callers must pass `NULL` for unsupported feature dimensions consistently.
- **Study notes:** Signature reflects optional capability toggles.

## `sources/base-system/systemd/src/shared/shared-forward.h`
- **Purpose:** Central forward-declaration hub for shared enums/structs/types.
- **Important symbols/config:** many `typedef enum` and `typedef struct` forward declarations plus callback typedefs.
- **Dependencies:** `sd-forward.h`.
- **Integration role:** Compile-time decoupling and reduced include fanout across shared code.
- **Risks:** Forward declarations can drift from full definitions if not maintained carefully.
- **Study notes:** Useful map of cross-module core types before deep-diving implementation files.

