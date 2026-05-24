# Research: sources/base-system/glibc/nscd/nscd_setup_thread.c

Source group: `group-002484-5170cdadcba4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/nscd/nscd_getai.c`
- **Purpose:** Client-side `getaddrinfo` lookup via nscd, using shared-memory cache when possible and Unix socket fallback otherwise.
- **Important symbols/config:** `__nscd_getai`, `__nss_not_use_nscd_hosts`, `__nss_have_localdomain`, `__hst_map_handle`; returns `-2` internally for GC-race retry flow.
- **Dependencies:** `nscd-client.h` map/socket helpers, `nscd_proto.h` wire structs (`ai_response_header`), `__readall`, `__nscd_cache_search`.
- **Integration role:** Builds `nscd_ai_result` payload for NSS resolver path; disables nscd-host use when daemon/cache unsupported or `LOCALDOMAIN` policy says bypass.
- **Risks:** Trust boundary on mapped records; code guards via rec-end checks, NUL checks, GC cycle validation, retry cap (5). Possible transient failures become fallback behavior.
- **Study notes:** Common pattern here (map lookup → socket fallback → GC-aware retry) repeats across other `nscd_get*` client files.

## FILE: `sources/base-system/glibc/nscd/nscd_getgr_r.c`
- **Purpose:** Client-side reentrant group lookups by name/GID against nscd cache/socket.
- **Important symbols/config:** `__nscd_getgrnam_r`, `__nscd_getgrgid_r`, static `nscd_getgr_r`, `__nss_not_use_nscd_group`, `__gr_map_handle`, `scratch_buffer` for member-length array.
- **Dependencies:** `grp.h`, `nscd-client` map/socket APIs, `__readall/__readvall`, `_itoa_word`.
- **Integration role:** Populates caller-provided `struct group` and string storage, including `gr_mem[]` pointers and trailing NULL entry.
- **Risks:** Large member lists can trigger `ERANGE`; mapped data may be inconsistent during GC; strict NUL-termination checks detect corruption.
- **Study notes:** Uses alignment-sensitive pointer setup and GC-cycle retries; this is a representative implementation for variable-length NSS records.

## FILE: `sources/base-system/glibc/nscd/nscd_gethst_r.c`
- **Purpose:** Client-side host lookups (`gethostbyname`, `gethostbyname2`, `gethostbyaddr`) via nscd.
- **Important symbols/config:** `__nss_not_use_nscd_hosts`, `__nss_have_localdomain`, `__nscd_get_nl_timestamp`, `__hst_map_handle`, static `nscd_gethst_r`.
- **Dependencies:** resolver internals (`resolv-internal.h`), address constants (`INADDRSZ/IN6ADDRSZ`), nscd helper APIs.
- **Integration role:** Fills `struct hostent` with aliases and address vectors; supports AF_INET/AF_INET6 and mixed-response handling.
- **Risks:** Unaligned `aliases_len` in mapped data handled via copy; GC race can corrupt interpreted lengths; careful bounds checks and retry logic mitigate.
- **Study notes:** `LOCALDOMAIN` environment disables nscd-host path; timestamp accessor is used for resolver config coherence checks.

## FILE: `sources/base-system/glibc/nscd/nscd_getpw_r.c`
- **Purpose:** Client-side passwd lookups by name/UID using nscd mapping or socket.
- **Important symbols/config:** `__nss_not_use_nscd_passwd`, `__nscd_getpwnam_r`, `__nscd_getpwuid_r`, static `map_handle`.
- **Dependencies:** `pwd.h`, `_itoa_word`, nscd map/socket helpers.
- **Integration role:** Writes `struct passwd` pointer fields into caller buffer and copies record string payload.
- **Risks:** Buffer-too-small path returns `ERANGE`; mapped corruption guarded by rec-end + NUL checks; GC race handled with retry/unmap fallback.
- **Study notes:** Simpler than group/host/service paths because no pointer arrays/alias-length vectors.

## FILE: `sources/base-system/glibc/nscd/nscd_getserv_r.c`
- **Purpose:** Client-side services DB lookups (`getservbyname`, `getservbyport`) via nscd.
- **Important symbols/config:** `__nss_not_use_nscd_services`, `__serv_map_handle`, key format `"<crit>/<proto>"`, `alloca` vs `malloc` decisions.
- **Dependencies:** `netdb` servent layout via headers in proto/client files, `_itoa_word`, read helpers.
- **Integration role:** Decodes service record (`s_name`, `s_proto`, aliases, port) for NSS callers.
- **Risks:** Alias-length array may be unaligned/corrupt during GC; dynamic allocation cleanup paths are subtle (alias buffer + key).
- **Study notes:** Good example of composite-key cache design and careful ownership handling across retry loops.

## FILE: `sources/base-system/glibc/nscd/nscd_helper.c`
- **Purpose:** Core client-side nscd transport/mapping utilities shared by all nscd NSS frontends.
- **Important symbols/config:** `wait_on_socket`, `__readall`, `__readvall`, `open_socket`, `__nscd_open_socket`, `__nscd_get_mapping`, `__nscd_get_map_ref`, `__nscd_cache_search`, `EXTRA_RECEIVE_TIME`.
- **Dependencies:** Unix sockets, poll/readv/recvmsg with `SCM_RIGHTS`, mmap, nss hash (`__nss_hash`), atomic ops in mapped cache traversal.
- **Integration role:** Establishes protocol I/O, imports shared-memory DB FDs from daemon, validates DB headers/version/timestamps, safely searches hash buckets.
- **Risks:** Concurrency/GC races in shared memory are central risk; mitigated with cycle checks, alignment checks, loop caps, reference counters, timed waits.
- **Study notes:** This file defines the trust and robustness model for mapped nscd reads; most client files rely on its invariants.

## FILE: `sources/base-system/glibc/nscd/nscd_initgroups.c`
- **Purpose:** Client-side `initgroups`/`getgrouplist` retrieval from nscd.
- **Important symbols/config:** `__nscd_getgrouplist`, external `__gr_map_handle`, request type `INITGROUPS`.
- **Dependencies:** group nscd mapping/socket APIs and header types.
- **Integration role:** Fetches supplemental group IDs, grows caller buffer, ensures primary `group` is included.
- **Risks:** Assumes `gid_t` size equals `int32_t` (asserted); buffer growth failure leaves partial behavior; GC retry logic same as others.
- **Study notes:** `limit` parameter is accepted but unused in this implementation path.

## FILE: `sources/base-system/glibc/nscd/nscd_netgroup.c`
- **Purpose:** Client-side netgroup operations: materialized `setnetgrent` data and boolean `innetgr`.
- **Important symbols/config:** `__nss_not_use_nscd_netgroup`, static `map_handle`, key encoding for `innetgr` uses `\1` separators for present fields.
- **Dependencies:** nscd map/socket helpers, netgroup response headers.
- **Integration role:** Bridges NSS netgroup APIs with nscd cache; initializes `__netgrent` state for iteration.
- **Risks:** For mapped `setnetgrent` path, returned data pointer references mapped memory lifetime; caller behavior depends on broader netgroup consumption semantics.
- **Study notes:** `innetgr` has compact response (`result` int), while `setnetgrent` can return larger serialized netgroup expansion blob.

## FILE: `sources/base-system/glibc/nscd/nscd_proto.h`
- **Purpose:** Public internal interface for glibc<->nscd client hooks and shared state flags.
- **Important symbols/config:** `__nss_not_use_nscd_*` globals; declarations for all `__nscd_get*` functions; `NSS_NSCD_RETRY`.
- **Dependencies:** system structs (`passwd`, `group`, `hostent`, `servent`) and opaque `nscd_ai_result`.
- **Integration role:** Contract layer used by NSS code to call nscd client helpers.
- **Risks:** Global disable flags are process-wide state; behavior can shift after one failure path.
- **Study notes:** Good index of nscd-supported NSS operations.

## FILE: `sources/base-system/glibc/nscd/nscd_setup_thread.c`
- **Purpose:** Stub worker-thread setup implementation.
- **Important symbols/config:** `setup_thread(struct database_dyn *db)` returns `0` unconditionally.
- **Dependencies:** `nscd.h`.
- **Integration role:** Placeholder for platforms/configurations where no per-thread setup is required.
- **Risks:** None in current form; only risk is assuming hook side effects that are absent.
- **Study notes:** Indicates thread setup is optional/overridable in other build variants.

## FILE: `sources/base-system/glibc/nscd/nscd_stat.c`
- **Purpose:** nscd statistics serialization (server side) and retrieval/printing (client tool side).
- **Important symbols/config:** `STATDATA_VERSION_FULL` with SELinux layout flags, `struct statdata`, `send_stats`, `receive_print_stats`.
- **Dependencies:** nscd daemon globals (`debug_level`, `dbs`, thread counters), socket messaging, optional SELinux AVC stats.
- **Integration role:** Implements `GETSTAT` protocol path and user-facing formatted diagnostics.
- **Risks:** Tight struct version coupling; mismatched sender/receiver versions hard-fail with `EINVAL`.
- **Study notes:** Includes authorization check (`root` or configured `stat_user`) before requesting stats.

## FILE: `sources/base-system/glibc/nscd/pwdcache.c`
- **Purpose:** Server-side passwd cache population, reload, negative caching, and response emission.
- **Important symbols/config:** `cache_addpw`, `addpwbyname`, `addpwbyuid`, `readdpwby*`, static `disabled/notfound` headers.
- **Dependencies:** NSS backend calls `__getpwnam_r/__getpwuid_r`, nscd mempool/cache primitives, `scratch_buffer`, locking (`db->lock`, optional prune lock).
- **Integration role:** Converts NSS lookup results into nscd cache dataset format and indexes by both name and uid (with propagation rules).
- **Risks:** Complex lock/ownership paths; stale-record retention on transient errors; correctness depends on record comparison logic during reload.
- **Study notes:** Writes response to client before cache insertion to reduce client wait under lock contention.

## FILE: `sources/base-system/glibc/nscd/res_hconf.c`
- **Purpose:** Wrapper include to reuse resolver host-conf implementation inside nscd build context.
- **Important symbols/config:** Macro symbol remaps (`__ioctl`, `__socket`, etc.) and `__fxprintf` suppression.
- **Dependencies:** Includes `../resolv/res_hconf.c` directly.
- **Integration role:** Adapts shared resolver code without duplicating logic.
- **Risks:** Include-by-source and macro renaming can be brittle across upstream resolver internal changes.
- **Study notes:** Minimal glue file; behavior mostly lives in included resolver source.

## FILE: `sources/base-system/glibc/nscd/selinux.c`
- **Purpose:** SELinux policy enforcement and AVC integration for nscd request authorization.
- **Important symbols/config:** `selinux_enabled`, request→permission map `perms[]`, `nscd_request_avc_has_perm`, `nscd_avc_init`, optional audit/capability helpers.
- **Dependencies:** libselinux AVC API, optional libaudit/libcap, pthread callbacks for AVC internals.
- **Integration role:** Checks peer context against nscd context per request type; exports AVC stats for diagnostics.
- **Risks:** Uses deprecated SELinux APIs (explicitly documented); deny/error mapping is coarse at `avc_has_perm` stage; policy dynamics are acknowledged as imperfectly cached.
- **Study notes:** Contains capability-preservation flow for audit logging when running as root.

## FILE: `sources/base-system/glibc/nscd/selinux.h`
- **Purpose:** SELinux feature interface and compile-time fallbacks for nscd.
- **Important symbols/config:** Declares SELinux entry points/capability helpers under `HAVE_SELINUX`; macro no-op stubs otherwise.
- **Dependencies:** `nscd.h`, optional `<sys/capability.h>`.
- **Integration role:** Keeps call sites portable regardless of SELinux build support.
- **Risks:** Macro stubs can hide missing runtime enforcement in non-SELinux builds by design.
- **Study notes:** Central toggle header for SELinux-dependent code paths.

## FILE: `sources/base-system/glibc/nscd/servicescache.c`
- **Purpose:** Server-side services DB cache handling (lookup result encoding, caching, reload, negative entries).
- **Important symbols/config:** `cache_addserv`, `addservbyname/port`, `readdservbyname/port`, static `disabled/notfound`.
- **Dependencies:** NSS calls `__getservbyname_r/__getservbyport_r`, nscd mempool/cache infra, `scratch_buffer`.
- **Integration role:** Serializes `servent` with alias-length table + alias blob; stores key (`name/proto` or `port/proto`) and returns response to clients.
- **Risks:** Variable-length alias packing requires strict consistency; transient `EAGAIN` behavior keeps/refreshes old data.
- **Study notes:** Mirrors passwd cache architecture but keyed by protocol-qualified service identifiers.

## FILE: `sources/base-system/glibc/nscd/tst-nscd-basic.c`
- **Purpose:** End-to-end functional test of nscd behavior across passwd/group/grouplist/hosts/netgroup/services.
- **Important symbols/config:** `setup_files`, `all_tests`, `invalidate` hook (`support_nscd_invalidate`), large synthetic datasets (large GECOS/group/many groups).
- **Dependencies:** glibc test support framework (`support_nscd_*`, `check_*` helpers), NSS APIs under test.
- **Integration role:** Validates behavior without nscd, with nscd live, repeated cached reads, and explicit invalidation paths.
- **Risks:** Environment-coupled expectations (custom `/etc` fixture, no network assumptions); failures may expose timing/cache invalidation bugs.
- **Study notes:** Specifically targets large-record regressions (including historical short-write scenarios) and netgroup semantics.

