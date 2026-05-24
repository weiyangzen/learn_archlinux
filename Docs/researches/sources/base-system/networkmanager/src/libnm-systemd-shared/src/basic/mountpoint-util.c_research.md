# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/mountpoint-util.c

Source group: `group-004063-298803e29a13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hexdecoct.c`
- **Purpose:** Encoding/decoding helpers for octal/decimal/hex and base64 (decode path active; large base32/base64 encode blocks are `NM_IGNORED`).
- **Important symbols/config:** `octchar`/`unoctchar`, `decchar`/`undecchar`, `hexchar`/`unhexchar`, `hexmem`, `unhexmem_full`, `urlsafe_base64char`, `unbase64char`, `unbase64mem_full`; `secure` flag enables cleanup erasure on decode buffers.
- **Dependencies:** `alloc-util.h` (`new`, cleanup helpers), `memory-util.h` (`CLEANUP_ERASE_PTR`), `string-util.h` (`WHITESPACE`, `isempty`-style helpers), `macro.h`.
- **Integration role:** Shared low-level parser for config/protocol material that carries hex/base64 payloads; tolerant to interspersed whitespace; supports both standard and URL-safe base64 alphabets on input.
- **Risks:** Header declares APIs that are compiled out in this fork (`base32*`, `base64mem*`, `hexdump`), so call-site/link consistency depends on broader build guards; padding handling in `unbase64mem_full` is strict and returns `-ENAMETOOLONG` for trailing non-whitespace.
- **Study notes:** Trace where `secure=true` is used to identify secret-bearing decode paths; verify callers expect returned data to be NUL-terminated binary buffer (`*z=0` sentinel).

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hexdecoct.h`
- **Purpose:** Public interface for numeric/base encoders-decoders.
- **Important symbols/config:** Inline convenience wrappers `unhexmem`, `unbase64mem`, `base64mem`; attribute contracts (`_const_`, `_pure_`, `_nonnull_if_nonzero_`).
- **Dependencies:** `macro.h` for attribute macros and `SIZE_MAX`.
- **Integration role:** Central include for callers across libnm-systemd-shared that need compact binary-text conversions.
- **Risks:** Declares functions potentially not present in this patched source (`NM_IGNORED` blocks), creating possible dead API surface unless other units provide stubs.
- **Study notes:** Compare with final link map to confirm which declared symbols are actually exported in this NetworkManager-adapted tree.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hostname-util.c`
- **Purpose:** Hostname character/format validation and localhost name detection.
- **Important symbols/config:** `valid_ldh_char`, `hostname_is_valid(flags)`, `is_localhost`; special case `".host"` gated by `VALID_HOSTNAME_DOT_HOST`; optional `?` via `VALID_HOSTNAME_QUESTION_MARK`.
- **Dependencies:** `string-util.h` (case-insensitive suffix checks), `macro.h` flag helpers, `HOST_NAME_MAX`.
- **Integration role:** Validation guard before hostname assignment, DNS-related logic, and special synthetic host handling.
- **Risks:** Validation is intentionally stricter than full DNS rules; may reject valid DNS names accepted elsewhere; trailing-dot acceptance requires both flag and at least two dots (non-obvious policy).
- **Study notes:** Audit call sites for chosen `ValidHostnameFlags`, because behavior materially changes for provisioning and container-related hostnames.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hostname-util.h`
- **Purpose:** Hostname utility contracts and synthetic hostname classifiers.
- **Important symbols/config:** `ValidHostnameFlags`, `hostname_is_valid`, inline predicates `is_gateway_hostname`, `is_outbound_hostname`, `_localdnsstub`, `_localdnsproxy`.
- **Dependencies:** `macro.h`, `strv.h` for string set macros.
- **Integration role:** Gives DNS/mDNS and resolver code standardized checks for special host tokens.
- **Risks:** Declares functions currently compiled out (`get_default_hostname_raw`, `hostname_cleanup`, `get_pretty_hostname`) if not backed elsewhere.
- **Study notes:** Synthetic hostname helpers imply resolver-side semantic shortcuts; map where these names are interpreted.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/in-addr-util.c`
- **Purpose:** IPv4/IPv6 address predicates, equality, string conversion, parsing, prefix arithmetic, and endpoint formatting.
- **Important symbols/config:** `in*_addr_is_null/link_local/multicast/localhost`, `in_addr_prefix_nth`, `in_addr_prefix_range`, `in_addr_to_string`, `in_addr_port_ifindex_name_to_string`, `in_addr_from_string(_auto)`.
- **Dependencies:** libc networking APIs (`inet_pton`, `inet_ntop`), endian helpers, parse helpers, string alloc/format helpers.
- **Integration role:** Foundational address logic used by DHCP/DNS/routing components and serialization paths.
- **Risks:** `in_addr_prefix_nth` rejects `prefixlen<=0` (`-ERANGE`), so “/0 network stepping” is unsupported by design; many header-declared helpers are `NM_IGNORED` here, so API availability may differ from upstream systemd.
- **Study notes:** Review all callers of `in_addr_port_ifindex_name_to_string` for expected format `addr%ifindex#servername`, especially IPv6 + port bracket handling.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/in-addr-util.h`
- **Purpose:** Type definitions and API surface for address-family-agnostic IP operations.
- **Important symbols/config:** `union in_addr_union`, `struct in_addr_data`, convenience format macros (`IN_ADDR_TO_STRING`, `IN*_ADDR_PREFIX_TO_STRING`), `FAMILY_ADDRESS_SIZE`.
- **Dependencies:** socket headers, hash framework, macro framework.
- **Integration role:** Shared contract layer allowing consumers to treat IPv4/IPv6 uniformly.
- **Risks:** Inline `in_addr_data_is_set` currently returns `in_addr_data_is_null(a)` (likely inverted semantics bug in this snapshot); numerous declared funcs may be absent due to `NM_IGNORED`.
- **Study notes:** Verify this header against upstream/systemd version for local patch drift; especially check the `is_set` inline helper usage impact.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/inotify-util.c`
- **Purpose:** Safe iteration over packed `inotify_event` buffers and watch-registration wrappers.
- **Important symbols/config:** `inotify_event_next`, `inotify_add_watch_fd`, `inotify_add_watch_and_warn`.
- **Dependencies:** `fd-util.h` (`FORMAT_PROC_FD_PATH`, `proc_fd_enoent_errno`), logging, inotify libc API.
- **Integration role:** Prevents OOB parsing of kernel event buffers and standardizes logging/error mapping for watch setup.
- **Risks:** Iterator trusts caller-provided `size`; malformed kernel/userspace buffers are dropped with log only; fd-based watch uses `/proc/self/fd` path, so `/proc` availability matters.
- **Study notes:** Check consumers use `FOREACH_INOTIFY_EVENT*` macros to preserve bounds checks consistently.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/inotify-util.h`
- **Purpose:** Inotify buffer sizing, iteration macros, and wrapper declarations.
- **Important symbols/config:** `INOTIFY_EVENT_MAX`, `union inotify_event_buffer`, `FOREACH_INOTIFY_EVENT(_WARN)`.
- **Dependencies:** `sys/inotify.h`, `log.h`.
- **Integration role:** Gives call sites a canonical stack buffer shape and loop pattern.
- **Risks:** Macro arguments are evaluated multiple times (documented for `_FULL` style), so avoid side-effect expressions.
- **Study notes:** Confirm `NAME_MAX` assumptions align with target libc/kernel headers in all build environments.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/io-util.c`
- **Purpose:** Robust read/poll wrappers with EINTR/EAGAIN handling and poll abstraction.
- **Important symbols/config:** `loop_read`, `loop_read_exact`, `ppoll_usec_full`, `fd_wait_for_event`.
- **Dependencies:** `time-util.h` (`USEC_INFINITY`, timespec conversion), polling syscalls, errno wrappers.
- **Integration role:** Shared nonblocking/blocking I/O primitives for fd consumers.
- **Risks:** `ppoll_usec_full` intentionally does not hide `EINTR`; callers must retry policy-manage signals; header declares write/flush helpers compiled out in this source.
- **Study notes:** Track call sites of `loop_read(..., do_poll=true)` for potential indefinite waits.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/io-util.h`
- **Purpose:** IO utility declarations and file-size sanity helpers.
- **Important symbols/config:** `loop_read*`, `loop_write*`, `ppoll_usec*`, `FILE_SIZE_VALID(_OR_INFINITY)`.
- **Dependencies:** `time-util.h`, poll types, macro attributes.
- **Integration role:** Normalizes fd operation semantics across modules.
- **Risks:** Declares symbols not implemented in active C (`flush_fd`, `loop_write_full`, `pipe_eof`, `sparse_write`) unless provided elsewhere.
- **Study notes:** Check link targets and conditional compilation in users before relying on disabled routines.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/iovec-util.h`
- **Purpose:** iovec composition, duplication, comparison, cleanup, and append APIs.
- **Important symbols/config:** `iovec_total_size`, `iovec_increment`, `IOVEC_MAKE_STRING`, `iovec_done_erase`, `iovec_memdup`, `iovec_append`.
- **Dependencies:** `alloc-util.h`, `iovec-util-fundamental.h`, `memory-util` helpers via inline use.
- **Integration role:** Shared scatter/gather utility layer for structured logging, IPC, and message formatting.
- **Risks:** Some functions are only declared here; implementation location must be tracked to avoid unresolved references.
- **Study notes:** `iovec_done_erase` implies sensitive payload cleanup patterns; identify security-sensitive iovec lifecycles.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/label.c`
- **Purpose:** Minimal global hook registry for pre/post labeling operations.
- **Important symbols/config:** static `label_ops`, `label_ops_set/reset/pre/post`.
- **Dependencies:** `label.h`, `macro.h`, errno constants.
- **Integration role:** Indirection point for optional MAC/label backends (SELinux-like workflow) without hard dependency.
- **Risks:** Process-global singleton; `label_ops_set` is one-shot (`-EBUSY` after set), no locking shown.
- **Study notes:** Inspect initialization order and threading model where hooks are installed/reset.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/label.h`
- **Purpose:** Interface for pluggable labeling callbacks.
- **Important symbols/config:** `LabelOps{pre,post}`, setup/reset invocations.
- **Dependencies:** standard types only.
- **Integration role:** Lets higher layers inject policy-specific label actions around filesystem object creation.
- **Risks:** Callback contracts are implicit (error semantics and path/dirfd expectations not documented here).
- **Study notes:** Locate concrete `LabelOps` providers in repo to understand real behavior.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/list.h`
- **Purpose:** Intrusive doubly-linked-list macro framework.
- **Important symbols/config:** `LIST_HEAD/FIELDS`, insert/remove/find/iterate/join/pop/clear macros.
- **Dependencies:** `macro.h` (`assert`, `UNIQ_T`, statement-expr support).
- **Integration role:** Core container primitive avoiding heap wrapper allocations.
- **Risks:** Macro-heavy API with multiple-evaluation/side-effect hazards; requires strict field naming discipline.
- **Study notes:** Verify consumer structs always call `LIST_INIT` and avoid mixing list domains on same fields.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/locale-util.c`
- **Purpose:** Runtime check for “UTF-8 locale effectively available” with caching.
- **Important symbols/config:** `is_locale_utf8_impl`, env override `SYSTEMD_UTF8`, `is_main_thread` gate, static cached result.
- **Dependencies:** libc locale APIs (`setlocale`, `nl_langinfo`), env/util/log helpers.
- **Integration role:** Provides fast locale capability predicate to guard Unicode-sensitive behavior.
- **Risks:** Cache is process-static and not invalidated after environment/locale changes; non-main-thread path optimistic-true by design.
- **Study notes:** Confirm whether early calls happen before final locale setup; that determines correctness of cached value.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/locale-util.h`
- **Purpose:** Locale-related enums, APIs, gettext macros, and cleanup helpers.
- **Important symbols/config:** `LocaleVariable` enum, `_()/N_()` macros, `is_locale_utf8`, locale var conversion helpers.
- **Dependencies:** `libintl.h`, `locale.h`, `macro.h`.
- **Integration role:** Shared locale contract for parsing, message translation, and environment handling.
- **Risks:** Many declared functions are currently `NM_IGNORED` in C file (`get_locales`, validation/install checks, variable table conversion).
- **Study notes:** Check whether this module is consumed as header-only subset in NM fork.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/lock-util.h`
- **Purpose:** Locking abstraction over BSD flock, POSIX locks, OFD locks, plus lock-file helpers.
- **Important symbols/config:** `LockFile` struct, `make_lock_file*`, `lock_generic(_with_timeout)`, cleanup macros for unlock.
- **Dependencies:** `<fcntl.h>`, `<sys/file.h>`, `time-util.h`.
- **Integration role:** Unifies lock style selection for cross-subsystem file synchronization.
- **Risks:** Only declarations here; correctness depends on implementation details elsewhere (especially timeout semantics and signal interruption).
- **Study notes:** Map which `LockType` is used by each subsystem to reason about lock inheritance/fork behavior.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/log.h`
- **Purpose:** Logging API/macros with NM-specific adaptation of internal emitters.
- **Important symbols/config:** `LogTarget`, `LOG_NULL`, synthetic errno encoding macros, `log_full*`/`log_*` family, syntax logging macros, prefix helpers.
- **Dependencies:** syslog levels, `macro.h`, plus NM logging bridge symbols (`_nm_log_full`, `_nm_log_enabled_impl` via macro expansion context).
- **Integration role:** Central diagnostics surface across library code with consistent errno-returning macro semantics.
- **Risks:** Heavy macro indirection; behavior depends on build flags (`BUILD_MODE_DEVELOPER`, `LOG_TRACE`, `NM_THREAD_SAFE_ON_MAIN_THREAD`); some prototypes disabled by `NM_IGNORED`.
- **Study notes:** Understand `log_full_errno_zerook` return convention (negative errno-ish) before chaining in error paths.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/macro.h`
- **Purpose:** Core utility macros/inlines for overflow-safe math, pointer/int conversions, string-size constants, iteration, and generic helpers.
- **Important symbols/config:** `ALIGN_POWER2`, `GREEDY_ALLOC_ROUND_UP`, `container_of`, `DECIMAL_STR_MAX`, `READ_NOW`, `PTR_SUB1`, `FOREACH_ARGUMENT`.
- **Dependencies:** `constants.h`, `macro-fundamental.h`, compiler builtins.
- **Integration role:** Foundational portability/ergonomics layer used by nearly all modules.
- **Risks:** GCC/Clang extensions (statement expressions, `typeof`) tie code to GNU C family; misuse of conversion macros can hide truncation.
- **Study notes:** Treat this as required baseline when interpreting assertions/utility patterns in all sibling files.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/memory-util.c`
- **Purpose:** Memory helpers: cached page size, uniform-byte test, reverse-copy duplication, secure erase-and-free.
- **Important symbols/config:** `page_size` (thread-local cache), `memeqbyte`, `memdup_reverse`, `erase_and_free`.
- **Dependencies:** `alloc-util.h`, `memory-util.h`, `sysconf`, `explicit_bzero_safe`, `MALLOC_SIZEOF_SAFE`.
- **Integration role:** Shared primitives for security cleanup and low-level buffer handling.
- **Risks:** `erase_and_free` relies on allocator-size introspection; behavior for non-malloc pointers is undefined.
- **Study notes:** Identify where `erase_and_free` is used for secret data and ensure paired allocations are compatible.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/memory-util.h`
- **Purpose:** Memory utility interface plus many safe inline wrappers/macros.
- **Important symbols/config:** `PAGE_ALIGN*`, `memcpy_safe/mempcpy_safe/memcmp_safe`, `memcmp_nn`, `memeqzero`, `memmem_safe`, cleanup helpers, trivial ref/unref generator macros.
- **Dependencies:** `memory-util-fundamental.h`, libc memory APIs, `macro.h`.
- **Integration role:** Common safety wrappers reducing undefined behavior around zero-length or null pointers.
- **Risks:** `_pure_` on `page_size` with thread-local caching assumes deterministic process config; macro-generated refcount funcs expect `n_ref` field conventions.
- **Study notes:** Reuse of `DEFINE_TRIVIAL_*` indicates lightweight object ownership model in surrounding code.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/mempool.c`
- **Purpose:** Tile-based memory pool allocator with freelist reuse and pool trimming.
- **Important symbols/config:** `mempool_alloc_tile`, `mempool_alloc0_tile`, `mempool_free_tile`, `mempool_trim`; pool growth doubles tile count from `at_least`.
- **Dependencies:** `memory-util.h` for `PAGE_ALIGN`, logging (`FORMAT_BYTES`), assertions.
- **Integration role:** Reduces allocation churn for fixed-size frequently allocated objects.
- **Risks:** No internal synchronization (single-thread usage assumed); freelist stores next pointer in tile memory; `mempool_trim` performs O(freelist) scans per pool.
- **Study notes:** Track pool-specific `tile_size`/`at_least` settings for memory footprint tuning.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/mempool.h`
- **Purpose:** Mempool structure and API declarations plus convenience initializer macro.
- **Important symbols/config:** `struct mempool`, `DEFINE_MEMPOOL`, weak `mempool_enabled()`.
- **Dependencies:** basic stddef/bool headers.
- **Integration role:** Provides compile-time pool definitions for subsystems needing slab-like behavior.
- **Risks:** `mempool_enabled` weak symbol implies optional runtime policy; absent override behavior should be confirmed.
- **Study notes:** Inspect callers for conditional bypass when pooling disabled.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_fcntl.h`
- **Purpose:** Backfill missing libc `fcntl`/`openat` related constants.
- **Important symbols/config:** `F_DUPFD_QUERY`, `F_SEAL_EXEC`, `AT_HANDLE_FID`, `O_ACCMODE_STRICT`; large `RAW_O_LARGEFILE` compatibility block is disabled.
- **Dependencies:** `<fcntl.h>`.
- **Integration role:** Keeps source building against older glibc/musl while targeting newer kernel features.
- **Risks:** Hardcoded numeric constants must match kernel ABI; divergence across architectures/libcs can cause subtle runtime misbehavior.
- **Study notes:** Revalidate constants when toolchain baseline changes.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_fs.h`
- **Purpose:** Define missing filesystem ioctl/type constants.
- **Important symbols/config:** `EXT4_IOC_RESIZE_FS`, `FILEID_KERNFS`.
- **Dependencies:** `<linux/fs.h>`.
- **Integration role:** Enables feature use without newest userspace headers.
- **Risks:** Kernel header drift risk is low but present for undocumented/internal constants.
- **Study notes:** Check actual runtime kernel support before using these ioctls.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_pidfd.h`
- **Purpose:** PIDFD ioctl compatibility definitions and `pidfd_info` struct fallback.
- **Important symbols/config:** namespace-get ioctls (`PIDFD_GET_*`), `PIDFD_GET_INFO`, bitmask flags (`PIDFD_INFO_*`).
- **Dependencies:** `<linux/types.h>`, optional `<sys/pidfd.h>`.
- **Integration role:** Bridges evolving pidfd namespace/info APIs across libc versions.
- **Risks:** Struct/ioctl ABI must exactly match kernel expectation; mismatch can fail silently or with `EINVAL`.
- **Study notes:** Confirm with target kernel version matrix if these ioctls are exercised.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_random.h`
- **Purpose:** Compatibility for `GRND_INSECURE`.
- **Important symbols/config:** defines `GRND_INSECURE=0x0004` if missing; asserts value when present.
- **Dependencies:** `<sys/random.h>`, `macro.h`.
- **Integration role:** Allows uniform use of modern `getrandom` flags.
- **Risks:** Minimal; mainly compile-time portability.
- **Study notes:** Audit call sites to ensure insecure randomness is used intentionally and documented.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_socket.h`
- **Purpose:** Compatibility constants for newer socket options/SCM types.
- **Important symbols/config:** `SO_PASSPIDFD`, `SO_PEERPIDFD`, `SOL_SCTP`, `SCM_SECURITY`, `SCM_PIDFD`, `SCM_MAX_FD`.
- **Dependencies:** `<sys/socket.h>`.
- **Integration role:** Enables newer unix-socket credential/fd passing features with older libc headers.
- **Risks:** Numeric constant mismatch would affect runtime behavior; especially critical for ancillary message parsing.
- **Study notes:** Pair with runtime feature detection where possible.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_syscall.h`
- **Purpose:** Syscall wrapper compatibility layer; active subset primarily pidfd-related.
- **Important symbols/config:** fallback wrappers/macros for `pidfd_send_signal` and `pidfd_open`; many other wrappers are `NM_IGNORED`; `HAVE_CLONE` ia64 handling.
- **Dependencies:** `<sys/syscall.h>`, kernel UAPI headers, `missing_*` includes.
- **Integration role:** Allows direct syscall access when libc lacks wrappers.
- **Risks:** Macro aliasing (`#define pidfd_open missing_pidfd_open`) can obscure symbol origin and complicate debugging.
- **Study notes:** Verify compile-time `HAVE_*` defines from build system to know which wrappers are active.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/missing_wait.h`
- **Purpose:** Backfill `P_PIDFD` for `waitid`.
- **Important symbols/config:** define/assert `P_PIDFD == 3`.
- **Dependencies:** `<sys/wait.h>`, `macro.h`.
- **Integration role:** Enables pidfd-based wait paths on older libc.
- **Risks:** Very low; numeric constant is stable but should remain validated.
- **Study notes:** Check callers using `waitid(P_PIDFD, ...)` for fallback behavior.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/mountpoint-util.c`
- **Purpose:** In this fork, only active helper is mount-handle error classification.
- **Important symbols/config:** `is_name_to_handle_at_fatal_error`; everything else is inside `NM_IGNORED`.
- **Dependencies:** errno helper macros.
- **Integration role:** Gives callers a policy split between expected-context errors and hard failures for `name_to_handle_at`.
- **Risks:** Header exposes broad mount utility API, but implementation here is mostly disabled; potential linkage/API mismatch unless compensated elsewhere.
- **Study notes:** Locate where full mountpoint utilities are provided in NM tree or ensure consumers are also conditionally excluded.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/mountpoint-util.h`
- **Purpose:** Extensive mountpoint/filesystem utility interface and tmpfs sizing constants.
- **Important symbols/config:** `TMPFS_LIMITS_*`, mount-id lookup, mountpoint checks, fstype classification, mount API feature checks.
- **Dependencies:** fs/sys types.
- **Integration role:** Contract for mount/table logic across boot, namespace, and filesystem policy code.
- **Risks:** Large declared surface with little active implementation in provided `.c`; high risk of dead declarations in this adapted build.
- **Study notes:** Map actual object files linked into NetworkManager to determine usable subset.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/namespace-util.h`
- **Purpose:** Namespace metadata/types and process namespace operation API declarations.
- **Important symbols/config:** `NamespaceType`, `namespace_info[]`, namespace open/enter/query helpers, userns range validation.
- **Dependencies:** `pidref.h`, syscall/namespace constants via other modules.
- **Integration role:** Abstracts Linux namespace interactions for process isolation and inspection.
- **Risks:** Declaration-only here; correctness hinges on implementation elsewhere and kernel feature presence.
- **Study notes:** `userns_shift_range_valid` inline is security-relevant; confirm all map-parsing paths use it.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ordered-set.c`
- **Purpose:** Ordered-set convenience wrappers built on ordered hashmap.
- **Important symbols/config:** allocation/ensure helpers, consuming insert (`ordered_set_consume`), string dedupe insert helpers, merge and print routines.
- **Dependencies:** `ordered-set.h`/hashmap core, `strv.h`, file I/O helper for separator printing.
- **Integration role:** Common deterministic-set container for config/state collections preserving insertion order.
- **Risks:** Ownership semantics differ by function (`put` vs `consume`); misuse can leak or double-free.
- **Study notes:** Prefer `ordered_set_put_strdup*` for string keys to avoid lifetime bugs.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ordered-set.h`
- **Purpose:** Typed wrapper API/macro facade over `OrderedHashmap` as set.
- **Important symbols/config:** constructor/debug macros, inline set operations, iteration macros, cleanup helper.
- **Dependencies:** `hashmap.h` and debug macro plumbing.
- **Integration role:** Provides ergonomic ordered-set API without duplicate key/value structures.
- **Risks:** Cast-based abstraction (`OrderedSet*` ↔ `OrderedHashmap*`) assumes strict internal compatibility.
- **Study notes:** Iteration macros expose raw pointers; remove during iteration only with supported patterns.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/origin-id.h`
- **Purpose:** Macro template to embed module-origin identity checks into object types.
- **Important symbols/config:** `_DEFINE_ORIGIN_ID_HELPERS` generates static `origin_id`, `pthread_once` init, `name_origin_changed`.
- **Dependencies:** `random-util.h`, `pthread`, cached PID helper.
- **Integration role:** Detects cross-module object misuse (especially with duplicated statically linked libs).
- **Risks:** Relies on `origin_id` field existing in target type and consistent helper macro usage.
- **Study notes:** Track structs using this pattern to understand ABI/runtime safety checks in public APIs.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/parse-util.c`
- **Purpose:** String parsers for booleans/indices/fds and robust numeric conversions with explicit error semantics.
- **Important symbols/config:** `parse_boolean`, `parse_ifindex`, `parse_fd`, `safe_atou_full`, `safe_atoi`, `safe_atollu_full`, bounded typed variants; prefix logic supports `0b`/`0o`/`0x`.
- **Dependencies:** `string-util.h`, locale/log helpers, `parse-util.h` flags (`SAFE_ATO_*`).
- **Integration role:** Core defensive input parsing for config and runtime argument handling.
- **Risks:** Many parsers declared in header are `NM_IGNORED` in this source; callers may assume broader behavior than available; strict trailing-character rejection can surprise permissive callers.
- **Study notes:** `safe_atou_full` differentiates format errors vs range errors carefully; preserve this when wrapping in higher-level parsers.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/parse-util.h`
- **Purpose:** Full parse utility API and numeric parsing flag definitions.
- **Important symbols/config:** `SAFE_ATO_REFUSE_*` flags, typed `safe_ato*` family, parsing helpers for size/range/ports/loadavg, `nft_identifier_valid`.
- **Dependencies:** `macro.h`, integer limits/types.
- **Integration role:** Shared parser contract for the codebase.
- **Risks:** Header advertises many functions currently disabled in `.c` via `NM_IGNORED`; portability of inline type-size assertions depends on platform model.
- **Study notes:** Treat this as upstream-like superset API; in this fork, verify availability before adding new calls.

