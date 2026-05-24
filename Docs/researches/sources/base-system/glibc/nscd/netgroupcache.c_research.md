# Research: sources/base-system/glibc/nscd/netgroupcache.c

Source group: `group-002483-2c821f088eb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nscd/Depend`
- Purpose: Declares subdir build dependencies for `nscd` on `nptl` and `htl`.
- Important symbols/configuration: Plain dependency list (`nptl`, `htl`), no logic.
- Dependencies: Threading/runtime layers in glibc build graph.
- Integration role: Ensures `nscd` is built after required threading components.
- Risks: Minimal; wrong entries would break build ordering.
- Study notes: Cross-check with top-level glibc build dependency conventions.

## FILE: `sources/base-system/glibc/nscd/Makefile`
- Purpose: Sub-makefile that defines how `nscd` and its modules/tests are built and linked.
- Important symbols/configuration: `nscd-modules`, `others += nscd`, `install-sbin := nscd`, SELinux/audit/cap conditional libs, PIE/LDFLAGS handling.
- Dependencies: `../Makeconfig`, `../Rules`, thread library (`shared-thread-library`/`static-thread-library`), optional `libselinux`, `libaudit`, `libcap`.
- Integration role: Central build orchestration for daemon sources and module object inclusion.
- Risks: Feature-flag combinations (`build-nscd`, `have-thread-library`, `have-selinux`) can silently alter binary capabilities.
- Study notes: Track which modules are compiled in your target config; this controls runtime behavior strongly.

## FILE: `sources/base-system/glibc/nscd/aicache.c`
- Purpose: Implements `GETAI` cache fill/reload path (`addhstai`, `readdhstai`) for address-info lookups.
- Important symbols/configuration: `addhstaiX`, `notfound`, `tryagain`, NSS lookup flow (`gethostbyname4_r`, fallback to `gethostbyname3_r/gethostbyname2_r`), TTL handling via `datahead_init_pos/neg`.
- Dependencies: NSS API internals, resolver context (`__resolv_context_get`), scratch buffers, `mempool_alloc`, `cache_add`, `writeall`.
- Integration role: Feeds hosts DB entries used by worker request handling and prune-time reload.
- Risks: Complex fallback/error paths; transient errors map to negative/non-cached responses; stack allocation fallback can avoid persistence unexpectedly.
- Study notes: Compare its reload/unchanged-record logic with `hstcache.c`; both implement similar stale-record replacement patterns.

## FILE: `sources/base-system/glibc/nscd/cache.c`
- Purpose: Core hash-cache operations: lookup (`cache_search`), insert (`cache_add`), and pruning/revalidation (`prune_cache`).
- Important symbols/configuration: `reload_count`, `readdfcts[]`, `gc_cycle`, `nentries`, prune mark array, check-file invalidation via `traced_file`.
- Dependencies: Hashing (`__nss_hash`), atomic ops, rwlocks/mutexes/condvars, per-type reload callbacks from `*_cache.c`.
- Integration role: Shared cache engine used by all service-specific modules and prune worker threads.
- Risks: Locking model uses read-lock for insert with lock-free bucket CAS; correctness depends on strict invariants and single-pruner assumptions.
- Study notes: Understand `first` semantics in hash entries and how stale entries are logically invalidated before GC compaction.

## FILE: `sources/base-system/glibc/nscd/cachedumper.c`
- Purpose: Offline/debug utility to parse and print persistent cache files in human-readable form.
- Important symbols/configuration: `nscd_print_cache`, `data_string`, parsing by `request_type`, optional verbosity by `debug_level`.
- Dependencies: Cache layout structs from `nscd.h`, `mmap`, inet formatting (`inet_ntop`).
- Integration role: Diagnostic tool for cache corruption/layout inspection, not part of normal request serving.
- Risks: Trusts on-disk structures; malformed files can produce misleading output despite basic mapping checks.
- Study notes: Useful for validating serialized wire/data layout per type (`GETAI`, `GETNETGRENT`, etc.).

## FILE: `sources/base-system/glibc/nscd/connections.c`
- Purpose: Main runtime engine: database setup, socket accept loops, worker/prune threads, request dispatch, invalidation, file-watch handling.
- Important symbols/configuration: global `dbs[]`, `reqinfo[]`, `serv2str[]`, `handle_request`, `start_threads`, `main_loop_poll/epoll`, privilege drop helpers.
- Dependencies: pthreads, UNIX sockets, optional inotify/netlink/epoll, SELinux hooks, cache APIs, NSS-backed add/reload functions.
- Integration role: Connects CLI/config startup to live daemon behavior and all per-service cache handlers.
- Risks: Highly concurrent; subtle races around pruning, readiness queues, descriptor lifetime, and inotify/netlink side effects.
- Study notes: Read with `nscd.c` and `cache.c` together to map full request lifecycle and lock boundaries.

## FILE: `sources/base-system/glibc/nscd/dbg_log.c`
- Purpose: Unified logging backend for debug mode (stderr/file) and daemon mode (syslog).
- Important symbols/configuration: `debug_level`, `set_logfile`, `init_logfile`, `dbg_log`.
- Dependencies: stdio, syslog, localtime/strftime.
- Integration role: Common observability path used throughout nscd code.
- Risks: Fixed-size buffers (`msg2[512]`, `msg[1024]`) truncate long logs.
- Study notes: Log routing depends on startup mode and config `logfile`/`debug-level`.

## FILE: `sources/base-system/glibc/nscd/dbg_log.h`
- Purpose: Logging interface and shared `debug_level` declaration.
- Important symbols/configuration: `dbg_log` format-checked prototype, `set_logfile`, `init_logfile`.
- Dependencies: None beyond C headers/macros.
- Integration role: Header contract imported across nscd modules.
- Risks: Very low; mainly ABI/header consistency.
- Study notes: Good entry point to find all debug instrumentation callsites.

## FILE: `sources/base-system/glibc/nscd/getgrgid_r.c`
- Purpose: Generates nscd-internal `__getgrgid_r` path via NSS template include.
- Important symbols/configuration: macros (`FUNCTION_NAME getgrgid`, `DATABASE_NAME group`, `DEEPCOPY_FN __copy_grp`, `MERGE_FN __merge_grp`, `#undef USE_NSCD`).
- Dependencies: `nss/getXXbyYY_r.c` template, group merge helpers.
- Integration role: Backend NSS query primitive used by group cache code.
- Risks: Template/macro coupling; behavior changes if shared template changes.
- Study notes: Compare with `getgrnam_r.c`; only lookup key type differs.

## FILE: `sources/base-system/glibc/nscd/getgrnam_r.c`
- Purpose: NSS-template instantiation for group lookup by name.
- Important symbols/configuration: `FUNCTION_NAME getgrnam`, same merge/deepcopy macros as gid variant.
- Dependencies: NSS template and grp merge implementation.
- Integration role: Called by `grpcache.c` when resolving `GETGRBYNAME`.
- Risks: Same template fragility as other generated lookup wrappers.
- Study notes: Keep in sync with `getgrgid_r.c` behavior assumptions in cache serialization.

## FILE: `sources/base-system/glibc/nscd/gethstbyad_r.c`
- Purpose: NSS-template instantiation for host lookup by address with TTL support.
- Important symbols/configuration: `FUNCTION_NAME gethostbyaddr2`, `EXTRA_PARAMS int32_t *ttlp`, wrapper `__gethostbyaddr_r`.
- Dependencies: NSS template, netdb resolver structures.
- Integration role: Used by host cache refresh/fill logic.
- Risks: IPv4/IPv6 length/type handling correctness is critical.
- Study notes: Wrapper bridges older `gethostbyaddr_r` API to extended `gethostbyaddr2_r`.

## FILE: `sources/base-system/glibc/nscd/gethstbynm3_r.c`
- Purpose: NSS-template instantiation for host lookup by name/family with TTL and canonical name outputs.
- Important symbols/configuration: `FUNCTION_NAME gethostbyname3`, `FUNCTION2_NAME gethostbyname2`, `HANDLE_DIGITS_DOTS`, `HAVE_AF`, wrapper `__gethostbyname2_r`.
- Dependencies: NSS template and resolver internals.
- Integration role: Primary lookup primitive behind `hstcache.c` and `aicache.c`.
- Risks: Name parsing/canonicalization behavior can affect cache key/result mismatch.
- Study notes: Important for understanding how DNS-style inputs are normalized before caching.

## FILE: `sources/base-system/glibc/nscd/getpwnam_r.c`
- Purpose: NSS-template instantiation for passwd lookup by name.
- Important symbols/configuration: `FUNCTION_NAME getpwnam`, `BUFLEN NSS_BUFLEN_PASSWD`, `#undef USE_NSCD`.
- Dependencies: NSS template.
- Integration role: Used by passwd cache module (`pwdcache.c`, not in this batch).
- Risks: Inherits template behavior; minimal local logic.
- Study notes: Pair with `getpwuid_r.c`.

## FILE: `sources/base-system/glibc/nscd/getpwuid_r.c`
- Purpose: NSS-template instantiation for passwd lookup by uid.
- Important symbols/configuration: `FUNCTION_NAME getpwuid`, numeric key path.
- Dependencies: NSS template.
- Integration role: Backend resolver for uid-based passwd cache entries.
- Risks: Same template-level risks.
- Study notes: Cache propagation between name/uid mirrors group module design.

## FILE: `sources/base-system/glibc/nscd/getsrvbynm_r.c`
- Purpose: NSS-template instantiation for service lookup by name/protocol.
- Important symbols/configuration: `FUNCTION_NAME getservbyname`, `DATABASE_NAME services`.
- Dependencies: NSS template and netdb service APIs.
- Integration role: Used by services cache module (`servicescache.c`).
- Risks: Protocol string handling (`tcp`/`udp`) affects cache key uniqueness.
- Study notes: Compare with by-port variant for shared serialization expectations.

## FILE: `sources/base-system/glibc/nscd/getsrvbypt_r.c`
- Purpose: NSS-template instantiation for service lookup by port/protocol.
- Important symbols/configuration: `FUNCTION_NAME getservbyport`.
- Dependencies: NSS template and netdb.
- Integration role: Backend for `GETSERVBYPORT` fills/reloads.
- Risks: Port endianness interpretation must match cache consumer.
- Study notes: `cachedumper.c` highlights stored port conversion details.

## FILE: `sources/base-system/glibc/nscd/grpcache.c`
- Purpose: Group-cache serialization, lookup invocation, response sending, cache insert/reload handling.
- Important symbols/configuration: `cache_addgr`, `addgrbyX`, disabled/notfound headers, dual-key propagation (`GETGRBYNAME`/`GETGRBYGID`), `db->propagate`.
- Dependencies: `__getgrnam_r`, `__getgrgid_r`, scratch buffers, mempool/cache primitives.
- Integration role: Handles live group requests and prune-driven refresh of group entries.
- Risks: Multi-key entry insertion ordering is delicate (`first` semantics); temporary allocation fallback changes persistence behavior.
- Study notes: Read comments around `first` and `propagate` carefully; it encodes invariant for shared `datahead`.

## FILE: `sources/base-system/glibc/nscd/hstcache.c`
- Purpose: Host cache logic for by-name/by-address, IPv4/IPv6, including TTL-aware positive/negative caching.
- Important symbols/configuration: `cache_addhst`, `addhstbyX`, `tryagain` vs `notfound`, one-address caching restriction.
- Dependencies: `__gethostbyname3_r`, `__gethostbyaddr2_r`, inet helpers, scratch buffers, mempool/cache.
- Integration role: Serves host lookup request types and background reload path.
- Risks: Explicitly avoids caching multi-address answers; can reduce hit rate or produce behavior surprises for load-balanced DNS names.
- Study notes: Important subtlety: cache key may differ from canonical host name, so key copy is appended explicitly.

## FILE: `sources/base-system/glibc/nscd/initgrcache.c`
- Purpose: Caches `initgroups` results (supplementary groups for user), including NSS module iteration and dedup.
- Important symbols/configuration: `addinitgroupsX`, static `group_database`, `notfound`, `compat_call` fallback, `_SC_NGROUPS_MAX` sizing.
- Dependencies: NSS switch internals (`__nss_database_get`, `__nss_lookup_function`), `initgroups-fallback.c`, mempool/cache.
- Integration role: Handles `INITGROUPS` requests and revalidation from prune thread.
- Risks: Complex NSS iteration + dynamic array growth; duplicate elimination and TRYAGAIN semantics affect correctness under backend instability.
- Study notes: Negative caching policy differs from other modules via `all_tryagain` aggregation.

## FILE: `sources/base-system/glibc/nscd/mem.c`
- Purpose: Memory allocator and GC/compaction for in-cache data area.
- Important symbols/configuration: `mempool_alloc`, `gc`, bitmap marking (`markrange`), `gc_cycle` odd/even protocol, optional file growth via `posix_fallocate`.
- Dependencies: db locks (`rwlock`, `memlock`), hash/data layout structs, atomics, `msync`.
- Integration role: Central storage lifecycle manager for all cached records.
- Risks: High-complexity move-and-fixup algorithm; any offset update bug can corrupt entire cache DB.
- Study notes: Understand alignment assumptions (`BLOCK_ALIGN`) and dual sort strategy (`sort_he`, `sort_he_data`) before modifying.

## FILE: `sources/base-system/glibc/nscd/netgroupcache.c`
- Purpose: Implements netgroup entry caching (`GETNETGRENT`) and membership tests (`INNETGR`).
- Important symbols/configuration: `addgetnetgrentX`, `addinnetgrX`, scratch-buffer builder, `do_notfound`, recursive group expansion via `needed_groups/known_groups`.
- Dependencies: NSS netgroup APIs (`setnetgrent/getnetgrent_r/endnetgrent`), mempool/cache, string triplet parsing.
- Integration role: Provides netgroup cache services and reloader callbacks used by prune machinery.
- Risks: Recursive group expansion and stack allocations can be fragile with large/deep netgroups; wildcard matching semantics are subtle.
- Study notes: Membership checks run against cached triplets, so correctness depends on serialized triplet layout and ordering.

## FILE: `sources/base-system/glibc/nscd/nscd-client.h`
- Purpose: Shared client/server protocol and on-disk/in-memory cache structure definitions.
- Important symbols/configuration: `NSCD_VERSION`, `request_type`, `request_header`, response headers, `datahead`, `hashentry`, `database_pers_head`, helper init fns.
- Dependencies: libc types, atomics, `nscd-types.h`, iovec/time/sys types.
- Integration role: ABI contract for daemon IPC and shared-memory mapping clients.
- Risks: Struct layout changes are compatibility-sensitive; versioning and alignment must remain stable.
- Study notes: This is the key schema file; many modules assume exact field semantics and padding behavior.

## FILE: `sources/base-system/glibc/nscd/nscd.c`
- Purpose: Daemon entrypoint: CLI parsing, mode selection (daemon/foreground/debug), startup/shutdown/invalidate commands, signal handling.
- Important symbols/configuration: argp options (`-d/-F/-f/-K/-g/-i/-t`), `nscd_open_socket`, `termination_handler`, paranoia restart support.
- Dependencies: `nscd_conf.c` parser, `nscd_init`, `start_threads`, SELinux init, inotify setup, PID/socket file management.
- Integration role: Top-level orchestrator that bridges config and runtime engine (`connections.c`).
- Risks: Daemonization/fork-monitoring complexity; shutdown/invalidate require root and depend on socket protocol correctness.
- Study notes: CLI operations (`--shutdown`, `-i`) are implemented as client messages to same daemon protocol.

## FILE: `sources/base-system/glibc/nscd/nscd.conf`
- Purpose: Example/default runtime configuration for all supported caches.
- Important symbols/configuration: global knobs (`threads`, `max-threads`, `server-user`, `reload-count`, `paranoia`) and per-db knobs (`enable-cache`, TTLs, `persistent`, `shared`, `max-db-size`, `auto-propagate`).
- Dependencies: Parsed by `nscd_conf.c`; values populate `dbs[]` fields used in `connections.c/cache.c`.
- Integration role: Primary operational tuning surface.
- Risks: Running alongside other caches (notably warning about `sssd`), overly long TTLs, or shared/persistent settings can cause stale/opaque behavior.
- Study notes: Compare defaults with distro/system policy; service-level TTLs differ intentionally (`services`/`netgroup` much longer).

## FILE: `sources/base-system/glibc/nscd/nscd.h`
- Purpose: Internal daemon header tying together DB state, constants, globals, and module prototypes.
- Important symbols/configuration: `database_dyn`, `traced_file`, cache path constants, lock/size defaults, exported function prototypes.
- Dependencies: Includes `nscd-client.h`, pthreads, system types, xmalloc wrappers.
- Integration role: Core internal interface across all `nscd` source files.
- Risks: Large shared header; small changes can create wide coupling or ABI/layout breakage internally.
- Study notes: Best map of subsystem boundaries (cache modules, memory manager, config, stats, threading).

## FILE: `sources/base-system/glibc/nscd/nscd.init`
- Purpose: SysV init script for start/stop/restart/status around `/usr/sbin/nscd`.
- Important symbols/configuration: kernel-version gate, pid/socket cleanup on stop, lockfile `/var/lock/subsys/nscd`.
- Dependencies: `/etc/init.d/functions`, filesystem paths in `/var/run/nscd` and `/var/db/nscd`.
- Integration role: Legacy service management entrypoint.
- Risks: Assumes specific distro conventions and paths; may diverge from systemd semantics.
- Study notes: Useful historical operational behavior reference, especially cleanup expectations for unprivileged run modes.

## FILE: `sources/base-system/glibc/nscd/nscd.service`
- Purpose: systemd unit definition for nscd lifecycle.
- Important symbols/configuration: `Type=forking`, `ExecStart`, `ExecStop --shutdown`, per-table `ExecReload -i ...`, `Restart=always`, `PIDFile`.
- Dependencies: systemd and installed `/usr/sbin/nscd`.
- Integration role: Modern service manager integration.
- Risks: Multiple `ExecReload` lines imply sequential invalidations; restart policy may mask crash loops.
- Study notes: Align this with distro packaging and socket/tmpfiles paths.

## FILE: `sources/base-system/glibc/nscd/nscd.tmpfiles`
- Purpose: tmpfiles rule to create runtime directory `/run/nscd`.
- Important symbols/configuration: `d /run/nscd 0755 root root`.
- Dependencies: systemd-tmpfiles.
- Integration role: Ensures socket/PID directory exists at boot.
- Risks: If omitted/misconfigured, daemon bind/pid creation fails.
- Study notes: Pair with service unit expectations (`PIDFile=/run/nscd/nscd.pid`).

## FILE: `sources/base-system/glibc/nscd/nscd_conf.c`
- Purpose: Parses `nscd.conf` and applies settings to global/runtime structures.
- Important symbols/configuration: `dbnames[]`, `find_db`, `nscd_parse_file`, parsing of per-db and global directives, sanity enforcement (max threads, db size floors).
- Dependencies: libc parsing/io APIs, passwd lookup for `stat-user`, globals from `nscd.h`.
- Integration role: Converts text config into runtime state before daemon start.
- Risks: Minimal validation for numeric parsing (`atol`/`atoi`); malformed values can degrade behavior without hard failure.
- Study notes: Important to track which directives are ignored/legacy (`secure services` removed elsewhere) and which mutate startup invariants (`paranoia`, `restart_interval`).

