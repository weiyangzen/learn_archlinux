# Research: sources/base-system/systemd/src/basic/statx-attribute-to-name.awk

Source group: `group-008585-87f04c0b136a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/basic/process-util.h`
- **Purpose:** Central process-management interface for `/proc` access, PID/PidRef introspection, fork/namespace helpers, scheduling/personality utilities, and wait/kill helpers.
- **Important symbols/config:** `procfs_file_alloca`, `ProcessCmdlineFlags`, `WaitFlags`, `ForkFlags` (notably namespace flags with threaded-program warning), `PID_AUTOMATIC`, `TASKS_MAX`, `PID_T_MAX`, `OPINIONATED_PERSONALITY_MASK`.
- **Dependencies/integration:** Pulls shared formatting/file/string helpers; consumed widely by modules needing process metadata, safe forking, and signal/wait behavior.
- **Risks/study notes:** Thread+`raw_clone`/namespace fork deadlock caveat is critical; many APIs rely on `/proc` readability and privilege boundaries; mixed `pid_t`/pointer conversions (`PID_TO_PTR`) require careful use.

## `sources/base-system/systemd/src/basic/procfs-util.c`
- **Purpose:** Implements procfs/sysctl reads/writes for task limits, CPU usage, and memory usage parsing.
- **Important symbols/config:** `procfs_tasks_set_limit()` clamps to `[20, TASKS_MAX]`; parses `/proc/loadavg`, `/proc/stat`, `/proc/meminfo`; `convert_meminfo_value_to_uint64_bytes()` enforces `kB`.
- **Dependencies/integration:** Uses `fileio`, parse helpers, time constants, and `TASKS_MAX` from process headers.
- **Risks/study notes:** Kernel/file format assumptions are strict (`MemTotal`, `MemAvailable`, `kB`); possible race/permission failure writing sysctls; conversion overflow handled but worth testing on edge values.

## `sources/base-system/systemd/src/basic/procfs-util.h`
- **Purpose:** Public API for procfs-derived process/task/cpu/memory metrics.
- **Important symbols/config:** `procfs_get_pid_max`, `procfs_tasks_set_limit`, `procfs_cpu_get_usage`, `procfs_memory_get_used` inline helper.
- **Dependencies/integration:** Thin facade used by higher-level resource/tuning logic.
- **Risks/study notes:** API contract depends on Linux procfs semantics.

## `sources/base-system/systemd/src/basic/psi-util.c`
- **Purpose:** Parses Linux PSI (pressure stall information) files and detects PSI support.
- **Important symbols/config:** `read_resource_pressure()` expects `avg10/avg60/avg300/total`; `pressure_resource_info[]`; `is_pressure_supported()` caches result thread-locally.
- **Dependencies/integration:** Uses parse utilities (`parse_loadavg_fixed_point`, `safe_atou64`) and file readers; shared by sd-event/PID1 pressure watch logic.
- **Risks/study notes:** Fails hard on duplicate/missing fields; PSI “files exist but unsupported” case handled via read errors, which is subtle and important.

## `sources/base-system/systemd/src/basic/psi-util.h`
- **Purpose:** PSI type definitions and API declarations.
- **Important symbols/config:** `PressureType`, `PressureResource`, `ResourcePressure`, defaults (`PRESSURE_DEFAULT_*`), `PressureResourceInfo`.
- **Dependencies/integration:** Links PSI parsing to env var naming for event/PID1 consumers.
- **Risks/study notes:** `PressureResource` validity checks are caller responsibility when using inline getter.

## `sources/base-system/systemd/src/basic/pthread-util.h`
- **Purpose:** Minimal assert-wrapped pthread mutex helpers.
- **Important symbols/config:** `pthread_mutex_lock_assert`, `pthread_mutex_unlock_assertp`.
- **Dependencies/integration:** Used with cleanup-style unlock patterns.
- **Risks/study notes:** Hard-assert behavior means lock/unlock errors are fatal.

## `sources/base-system/systemd/src/basic/random-util.c`
- **Purpose:** Random byte generation (best-effort and crypto-grade), entropy pool interaction, random range helper.
- **Important symbols/config:** `random_bytes()` uses `getrandom(..., GRND_INSECURE)` then `/dev/urandom`, then hashed fallback; `crypto_random_bytes()` blocks on secure RNG; `random_write_entropy()` supports `RNDADDENTROPY`; `random_u64_range()` avoids modulo bias.
- **Dependencies/integration:** Uses pid/time/auxv/sha256 helpers for fallback entropy mixing; used across IDs/tokens/nonces.
- **Risks/study notes:** Fallback PRNG explicitly non-crypto; `credit=true` path needs privileges and careful size bounds; understand distinction between `random_bytes` and `crypto_random_bytes`.

## `sources/base-system/systemd/src/basic/random-util.h`
- **Purpose:** Public random API and constants.
- **Important symbols/config:** `random_bytes` vs `crypto_random_bytes`, pool size bounds, `RANDOM_EFI_SEED_SIZE`, inline `random_u32/u64`.
- **Dependencies/integration:** Shared utility header for callers choosing security level.
- **Risks/study notes:** Callers must pick API by threat model.

## `sources/base-system/systemd/src/basic/ratelimit.c`
- **Purpose:** Time-window rate limiter implementation.
- **Important symbols/config:** `ratelimit_below()` window reset and burst counting; overflow guard with `UINT_MAX`; helpers for dropped count/end/remaining.
- **Dependencies/integration:** Uses monotonic clock utilities.
- **Risks/study notes:** Mutable struct is not internally synchronized; concurrent use needs external locking.

## `sources/base-system/systemd/src/basic/ratelimit.h`
- **Purpose:** `RateLimit` struct and inline helpers.
- **Important symbols/config:** `RATELIMIT_OFF`, `ratelimit_configured`, `ratelimit_reset`.
- **Dependencies/integration:** Common guard for logging/throttling paths.
- **Risks/study notes:** Initialization order matters (`interval`, `burst` first by design).

## `sources/base-system/systemd/src/basic/raw-clone.c`
- **Purpose:** Raw `clone(2)` wrapper with architecture-specific syscall handling.
- **Important symbols/config:** `raw_clone(flags)` asserts forbidden flag set; resets cached PID in child.
- **Dependencies/integration:** Used by fork/process helpers where glibc `clone()` semantics are undesirable.
- **Risks/study notes:** Major threaded-parent hazard (malloc lock state); forbidden flags must stay aligned with implementation constraints.

## `sources/base-system/systemd/src/basic/raw-clone.h`
- **Purpose:** Declaration for `raw_clone`.
- **Important symbols/config:** Exports `<sched.h>`.
- **Dependencies/integration:** Consumed by process forking code.
- **Risks/study notes:** API low-level; misuse can destabilize process state.

## `sources/base-system/systemd/src/basic/recurse-dir.c`
- **Purpose:** Modern fd-based recursive directory traversal with robust race/error handling.
- **Important symbols/config:** `readdir_all()`, `recurse_dir()`, event callbacks, optional sorting/type-ensuring, mount/depth skipping, unlink return actions.
- **Dependencies/integration:** Heavy use of `openat/statx/getdents64`, mountpoint/path utilities; foundation for safe tree walking in systemd.
- **Risks/study notes:** Complex callback contract and special return codes; TOCTOU/race scenarios are explicitly handled but subtle; depth/mount flags drastically change behavior.

## `sources/base-system/systemd/src/basic/recurse-dir.h`
- **Purpose:** Public traversal flags, events, callback contract, and directory-entry container type.
- **Important symbols/config:** `RecurseDirFlags`, `RecurseDirEvent`, control returns (`RECURSE_DIR_*`), `DirectoryEntries`.
- **Dependencies/integration:** Shared by cleanup/scanning code needing consistent recursive semantics.
- **Risks/study notes:** Error events encode `errno` into event range; callback must correctly decode and respond.

## `sources/base-system/systemd/src/basic/replace-var.c`
- **Purpose:** Replaces `@VAR@` placeholders using a caller-provided lookup callback.
- **Important symbols/config:** `get_variable()` accepts uppercase/underscore names; `replace_var()` reallocates as substitutions change length.
- **Dependencies/integration:** Generic templating primitive for config/text generation.
- **Risks/study notes:** Lookup must return allocated strings; malformed markers are copied literally; repeated realloc may be costly for huge texts.

## `sources/base-system/systemd/src/basic/replace-var.h`
- **Purpose:** Declaration of variable replacement utility.
- **Important symbols/config:** `replace_var(...)`.
- **Dependencies/integration:** Used where small templating is needed.
- **Risks/study notes:** Ownership/lifetime of callback return must match expectations.

## `sources/base-system/systemd/src/basic/rlimit-util.c`
- **Purpose:** Resource-limit parsing/formatting/apply helpers, including per-process fallback reads.
- **Important symbols/config:** `setrlimit_closest`, `rlimit_parse[_one]`, resource-specific parse table, `rlimit_nofile_*`, `pid_getrlimit` with `prlimit` then `/proc/$pid/limits` fallback.
- **Dependencies/integration:** Parses user-facing limit strings and applies kernel limits across services/process setup.
- **Risks/study notes:** RLIMIT semantics vary by resource (`NICE`, time/size units); fallback parsing depends on `/proc/$pid/limits` textual format; permission paths are nuanced.

## `sources/base-system/systemd/src/basic/rlimit-util.h`
- **Purpose:** rlimit API surface and constants/macros.
- **Important symbols/config:** `_RLIMIT_MAX`, `RLIMIT_MAKE_CONST`, parse/format/copy helpers, nofile bump/safe APIs.
- **Dependencies/integration:** Used in execution environment preparation.
- **Risks/study notes:** Arrays indexed by resource ID must be `_RLIMIT_MAX`-sized.

## `sources/base-system/systemd/src/basic/runtime-scope.c`
- **Purpose:** String mappings for runtime scope enum and CLI option form.
- **Important symbols/config:** `runtime_scope_table`, `runtime_scope_cmdline_option_table`.
- **Dependencies/integration:** Supports parsing/rendering scope in commands and configs.
- **Risks/study notes:** Enum/table alignment must be maintained.

## `sources/base-system/systemd/src/basic/runtime-scope.h`
- **Purpose:** Runtime scope enum and helper converting scope to AF_UNIX socket permissions.
- **Important symbols/config:** `RuntimeScope`, `runtime_scope_to_socket_mode()`.
- **Dependencies/integration:** Used in user/system/global mode components.
- **Risks/study notes:** `RUNTIME_SCOPE_GLOBAL` currently maps to invalid mode in helper (intentional unsupported path).

## `sources/base-system/systemd/src/basic/set.h`
- **Purpose:** Set abstraction layered on internal hashmap implementation.
- **Important symbols/config:** `set_put/get/remove/merge`, ensure/consume helpers, string helpers, iteration macros.
- **Dependencies/integration:** Core container used broadly; delegates behavior to `_hashmap_*` APIs.
- **Risks/study notes:** Hash ops selection controls key ownership/lifetime; misuse can leak or double-free.

## `sources/base-system/systemd/src/basic/sha256.c`
- **Purpose:** File hashing and SHA-256 text parsing/validation helpers.
- **Important symbols/config:** `sha256_fd(max_size guard)`, `parse_sha256`, `sha256_is_valid`.
- **Dependencies/integration:** Uses fundamental SHA-256 implementation and hex decode helpers.
- **Risks/study notes:** `max_size` overflow checks prevent unbounded hashing; parser enforces exact 64-hex chars.

## `sources/base-system/systemd/src/basic/sha256.h`
- **Purpose:** SHA-256 utility declarations plus export of fundamental implementation header.
- **Important symbols/config:** `sha256_fd`, `parse_sha256`, `sha256_is_valid`.
- **Dependencies/integration:** Bridges basic-layer callers to hash primitives.
- **Risks/study notes:** Callers must supply correctly sized digest buffers.

## `sources/base-system/systemd/src/basic/sigbus.c`
- **Purpose:** Installs SIGBUS handler to recover from BUS_ADRERR by remapping faulted page and queueing addresses.
- **Important symbols/config:** fixed queue `SIGBUS_QUEUE_MAX`, atomic push/pop, ref-counted install/reset.
- **Dependencies/integration:** Used for resilient mmap access patterns where missing pages may occur.
- **Risks/study notes:** Signal-handler safety is delicate; queue overflow returns `-EOVERFLOW`; remapping with `MAP_FIXED` changes memory semantics.

## `sources/base-system/systemd/src/basic/sigbus.h`
- **Purpose:** SIGBUS recovery API.
- **Important symbols/config:** `sigbus_install/reset/pop`.
- **Dependencies/integration:** Small interface around handler machinery.
- **Risks/study notes:** Requires disciplined install/reset pairing.

## `sources/base-system/systemd/src/basic/signal-util.c`
- **Purpose:** Signal setup/reset, conversion, pending-signal pop, propagation, and helper handlers.
- **Important symbols/config:** `reset_all_signal_handlers`, `signal_to_string/from_string`, `signal_code_to_string`, `propagate_signal`, `sigterm_process_group_handler`.
- **Dependencies/integration:** Core signal glue across daemons/tools.
- **Risks/study notes:** RT signal parsing rules are nuanced; propagation path intentionally avoids cached PID assumptions; async-signal context restrictions matter.

## `sources/base-system/systemd/src/basic/signal-util.h`
- **Purpose:** Signal helper declarations and convenience macros.
- **Important symbols/config:** `ignore_signals/default_signals`, `BLOCK_SIGNALS`, `SIGNAL_VALID`, `si_code_from_process`.
- **Dependencies/integration:** Header-level ergonomics used pervasively.
- **Risks/study notes:** Vararg macros rely on `-1` sentinel; misuse can silently skip signals.

## `sources/base-system/systemd/src/basic/siphash24.c`
- **Purpose:** SipHash-2-4 implementation for keyed hashing.
- **Important symbols/config:** state init/compress/finalize pipeline; string/iovec helpers; debug tracing under `ENABLE_DEBUG_SIPHASH`.
- **Dependencies/integration:** Used by hash ops and identity hashing in basic structures.
- **Risks/study notes:** Correct padding/inlen handling is critical; key management belongs to callers.

## `sources/base-system/systemd/src/basic/siphash24.h`
- **Purpose:** SipHash state/types and inline convenience wrappers.
- **Important symbols/config:** `struct siphash`, `siphash24_compress_typesafe`, `siphash24_compress_usec_t`.
- **Dependencies/integration:** Shared hashing API used by container/hash utilities.
- **Risks/study notes:** `siphash24()` requires non-null input for nonzero length.

## `sources/base-system/systemd/src/basic/socket-util.c`
- **Purpose:** Large socket utility layer: address parsing/printing/verification, peer creds/security, fd passing, buffer tuning, AF_UNIX/vsock helpers, netlink helpers, recv safety.
- **Important symbols/config:** `SocketAddress` validators/equality; `recvmsg_safe`; `send_one_fd`/`receive_one_fd`; `ifname_valid_full`; `socket_autobind`; `connect_unix_path`; `SOMAXCONN_DELUXE` usage context in header.
- **Dependencies/integration:** Integrates with process creds (`PidRef`), random generation, sysctl, path/fs helpers; foundational networking primitive across systemd.
- **Risks/study notes:** Cross-family edge cases are extensive (AF_UNIX length quirks, abstract names, long paths via `O_PATH`, control-message truncation/FD leaks); privilege-dependent socket options may fail partially.

## `sources/base-system/systemd/src/basic/socket-util.h`
- **Purpose:** Public socket helper API/types/macros.
- **Important symbols/config:** `union sockaddr_union`, `SocketAddress`, `CMSG_*` typed helpers, ifname validation flags, send/recv fd APIs, AF_UNIX/VSOCK parse functions.
- **Dependencies/integration:** Contract layer for networking code in basic/shared components.
- **Risks/study notes:** Caller must pass accurate `socklen_t` and family/type consistency; cmsg alignment macros are important on mixed-width architectures.

## `sources/base-system/systemd/src/basic/sort-util.c`
- **Purpose:** Safer wrappers around `bsearch/qsort/qsort_r` plus common comparators.
- **Important symbols/config:** `xbsearch_r` (userdata-aware binary search), `bsearch_safe_internal`, `qsort_safe`, `cmp_int/cmp_uint16/cmp_unsigned`.
- **Dependencies/integration:** Used where null/size-safe sorting/searching is required.
- **Risks/study notes:** Assumes valid comparators; overflow check on `nmemb*size` is a key safety detail.

## `sources/base-system/systemd/src/basic/sort-util.h`
- **Purpose:** Type-safe macros around sort/search wrappers.
- **Important symbols/config:** `typesafe_bsearch[_r]`, `typesafe_qsort[_r]`.
- **Dependencies/integration:** Compile-time type checking for comparator signatures.
- **Risks/study notes:** Macro type inference can be brittle with unusual pointer expressions.

## `sources/base-system/systemd/src/basic/sparse-endian.h`
- **Purpose:** Endianness conversion wrappers with sparse checker bitwise typing.
- **Important symbols/config:** `le16_t/be16_t/...`, redefined `htobe*/be*toh` etc., byte-order conditional swaps.
- **Dependencies/integration:** Used to prevent accidental endian mixing and satisfy static analysis.
- **Risks/study notes:** Relies on platform endian macros; interacts with system macro namespace by undefining standard names.

## `sources/base-system/systemd/src/basic/special.h`
- **Purpose:** Canonical constants for systemd special unit names/targets/slices/services.
- **Important symbols/config:** `SPECIAL_*` macros for boot/shutdown, fs/network, slices, dbus/journald, init scope/root mount.
- **Dependencies/integration:** Shared naming authority across unit generation, dependency logic, and documentation.
- **Risks/study notes:** String constants are API-like; renames are high-impact compatibility changes.

## `sources/base-system/systemd/src/basic/stat-util.c`
- **Purpose:** Rich filesystem/stat helpers: type verification, inode comparisons, statx wrappers, fs-type checks, read-only/network/temp fs checks, hashing helpers.
- **Important symbols/config:** `verify_*` family, `xstatx_full` with mandatory/optional masks and `XSTATX_MNT_ID_BEST`, `inode_same_at`, `stat_inode_[same|unmodified]`, hash ops for inode keys.
- **Dependencies/integration:** Connects path/fd/mount/file-handle APIs, siphash, filesystem groups; core for safe file identity and fs capability checks.
- **Risks/study notes:** Many race-sensitive code paths; fallback logic (`name_to_handle_at` -> `stat`) is subtle; mount-id support differs by kernel.

## `sources/base-system/systemd/src/basic/stat-util.h`
- **Purpose:** Public stat/fs utility API and inline helpers.
- **Important symbols/config:** verifier declarations, `xstatx_full`, inode comparison/hash interfaces, fs-type helpers, `stat_is_set/statx_is_set`.
- **Dependencies/integration:** Shared across modules needing robust filesystem/type checks.
- **Risks/study notes:** Callers must respect flags/contracts (`AT_EMPTY_PATH`, statx mask requirements).

## `sources/base-system/systemd/src/basic/static-destruct.c`
- **Purpose:** Executes registered static destructors from linker section metadata.
- **Important symbols/config:** `static_destruct_impl` switch over `StaticDestructorType`.
- **Dependencies/integration:** Runtime cleanup hook for static allocations in same linking unit.
- **Risks/study notes:** Type mismatch/corrupt section entries would be fatal (`assert_not_reached` path).

## `sources/base-system/systemd/src/basic/static-destruct.h`
- **Purpose:** Registration framework/macros for static-variable destruction.
- **Important symbols/config:** `STATIC_DESTRUCTOR_REGISTER`, `STATIC_ARRAY_DESTRUCTOR_REGISTER`, section attributes, weak section boundaries.
- **Dependencies/integration:** Enables explicit shutdown-time cleanup beyond compiler destructors.
- **Risks/study notes:** Only works within same linking unit; linker/section attributes are compiler-toolchain sensitive.

## `sources/base-system/systemd/src/basic/statx-attribute-to-name.awk`
- **Purpose:** Codegen script producing `statx_attribute_to_name()` switch.
- **Important symbols/config:** Emits C from token list (`case TOKEN: return "TOKEN"`).
- **Dependencies/integration:** Feeds generated `.inc` included by `stat-util.c`.
- **Risks/study notes:** Input list drift directly affects debug string coverage.

## `sources/base-system/systemd/src/basic/statx-mask-to-name.awk`
- **Purpose:** Codegen script producing `statx_mask_one_to_name()` switch.
- **Important symbols/config:** Same pattern as attribute script, for mask bits.
- **Dependencies/integration:** Supports human-readable statx mask diagnostics in `stat-util.c`.
- **Risks/study notes:** Missing tokens reduce observability, not core functionality.

## `sources/base-system/systemd/src/basic/stdio-util.c`
- **Purpose:** Safe `asprintf` wrapper returning `NULL` on allocation/format failure.
- **Important symbols/config:** `asprintf_safe`.
- **Dependencies/integration:** Common allocation-friendly formatting helper.
- **Risks/study notes:** Caller must check `NULL`; otherwise straightforward.

