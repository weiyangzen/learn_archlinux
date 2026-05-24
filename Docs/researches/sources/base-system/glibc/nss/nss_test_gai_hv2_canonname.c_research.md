# Research: sources/base-system/glibc/nss/nss_test_gai_hv2_canonname.c

Source group: `group-002488-a2e7a3bb3fcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nss/getprtname_r.c`
- **Purpose/symbols:** Thin NSS wrapper for `getprotobyname_r` path; sets `LOOKUP_TYPE=struct protoent`, `FUNCTION_NAME=getprotobyname`, `DATABASE_NAME=protocols`, argument macros for `name`.
- **Deps/integration/risks/study:** Includes generic `getXXbyYY_r.c`; explicitly `#undef USE_NSCD` (no protocol-file nscd path). Study with template file to see retry/error behavior.

### `sources/base-system/glibc/nss/getpw.c`
- **Purpose/symbols:** Implements legacy `getpw(uid, buf)` via `__getpw`; fetches `struct passwd` with `__getpwuid_r` and formats a passwd-style line with `sprintf`.
- **Deps/integration/risks/study:** Depends on `__sysconf(_SC_GETPW_R_SIZE_MAX)`, stack `alloca`, passwd NSS backend. Risks: legacy API, caller buffer overflow risk (`sprintf`), warning is emitted via `link_warning`.

### `sources/base-system/glibc/nss/getpwent.c`
- **Purpose/symbols:** Macro-instantiated non-reentrant passwd enumeration (`setpwent/getpwent/endpwent`), `DATABASE_NAME=passwd`, `BUFLEN=NSS_BUFLEN_PASSWD`.
- **Deps/integration/risks/study:** Uses `getXXent.c` template; integration point for NSS dispatch policy. Behavior depends heavily on template and `nsswitch` rules.

### `sources/base-system/glibc/nss/getpwent_r.c`
- **Purpose/symbols:** Reentrant passwd enumeration wrapper with same DB macros as above.
- **Deps/integration/risks/study:** Uses `getXXent_r.c`; caller-supplied buffer sizing/`ERANGE` handling is template-defined.

### `sources/base-system/glibc/nss/getpwnam.c`
- **Purpose/symbols:** Macro wrapper for `getpwnam`; key/value lookup in `passwd` DB with `name`.
- **Deps/integration/risks/study:** Uses `getXXbyYY.c`; non-reentrant API returns static storage semantics (template-driven).

### `sources/base-system/glibc/nss/getpwnam_r.c`
- **Purpose/symbols:** Reentrant `getpwnam_r` wrapper (`LOOKUP_TYPE=struct passwd`, DB `passwd`, arg `name`).
- **Deps/integration/risks/study:** Includes `nss/getXXbyYY_r.c`; robustness depends on buffer growth strategy in caller.

### `sources/base-system/glibc/nss/getpwuid.c`
- **Purpose/symbols:** Macro wrapper for `getpwuid` lookup by `uid`.
- **Deps/integration/risks/study:** Uses `getXXbyYY.c`; integrates with NSS backends listed for `passwd`.

### `sources/base-system/glibc/nss/getpwuid_r.c`
- **Purpose/symbols:** Reentrant `getpwuid_r` wrapper by `uid`.
- **Deps/integration/risks/study:** Uses `nss/getXXbyYY_r.c`; study with template for error/status mapping.

### `sources/base-system/glibc/nss/getrpcbyname.c`
- **Purpose/symbols:** Non-reentrant `getrpcbyname` wrapper (`struct rpcent`, DB `rpc`, `BUFLEN=1024`).
- **Deps/integration/risks/study:** `#undef USE_NSCD` (no rpc-file cache support). Template `getXXbyYY.c` determines final control flow.

### `sources/base-system/glibc/nss/getrpcbyname_r.c`
- **Purpose/symbols:** Reentrant wrapper for `getrpcbyname_r`.
- **Deps/integration/risks/study:** No NSCD path; uses `getXXbyYY_r.c`; buffer handling in template.

### `sources/base-system/glibc/nss/getrpcbynumber.c`
- **Purpose/symbols:** Non-reentrant `getrpcbynumber` wrapper by RPC number.
- **Deps/integration/risks/study:** No NSCD; template-generated lookup.

### `sources/base-system/glibc/nss/getrpcbynumber_r.c`
- **Purpose/symbols:** Reentrant `getrpcbynumber_r` wrapper.
- **Deps/integration/risks/study:** No NSCD; template handles retries/status transitions.

### `sources/base-system/glibc/nss/getrpcent.c`
- **Purpose/symbols:** RPC entry enumeration wrapper (`getrpcent`, `BUFLEN=1024`).
- **Deps/integration/risks/study:** No NSCD; uses `getXXent.c` without explicit set/end macros here.

### `sources/base-system/glibc/nss/getrpcent_r.c`
- **Purpose/symbols:** Reentrant RPC enumeration with `setrpcent/getrpcent/endrpcent`, `stayopen` support.
- **Deps/integration/risks/study:** No NSCD; template `getXXent_r.c` provides iteration state machine.

### `sources/base-system/glibc/nss/getservent.c`
- **Purpose/symbols:** Non-reentrant services enumeration wrapper (`getservent`, `BUFLEN=1024`).
- **Deps/integration/risks/study:** Uses `getXXent.c`; DB is implicitly services via template defaults/macros.

### `sources/base-system/glibc/nss/getservent_r.c`
- **Purpose/symbols:** Reentrant services enumeration with `setservent/endservent`, `stayopen`.
- **Deps/integration/risks/study:** Uses `getXXent_r.c`; backend order from `services:` nsswitch line.

### `sources/base-system/glibc/nss/getsgent.c`
- **Purpose/symbols:** Non-reentrant gshadow entry enumeration (`setsgent/getsgent/endsgent`), `BUFLEN=1024`.
- **Deps/integration/risks/study:** `USE_NSCD` disabled for shadow-related data; template `getXXent.c`.

### `sources/base-system/glibc/nss/getsgent_r.c`
- **Purpose/symbols:** Reentrant gshadow enumeration; adds `NO_COMPAT_NEEDED=1`.
- **Deps/integration/risks/study:** No NSCD; template `getXXent_r.c`; `NO_COMPAT_NEEDED` indicates compat-layer bypass for this path.

### `sources/base-system/glibc/nss/getsgnam.c`
- **Purpose/symbols:** Non-reentrant `getsgnam` (gshadow by name) wrapper.
- **Deps/integration/risks/study:** No NSCD; `getXXbyYY.c` controls fallback behavior.

### `sources/base-system/glibc/nss/getsgnam_r.c`
- **Purpose/symbols:** Reentrant `getsgnam_r` wrapper with `NO_COMPAT_NEEDED=1`.
- **Deps/integration/risks/study:** No NSCD; template-driven `ERANGE` behavior.

### `sources/base-system/glibc/nss/getspent.c`
- **Purpose/symbols:** Non-reentrant shadow enumeration wrapper (`setspent/getspent/endspent`), `BUFLEN=1024`.
- **Deps/integration/risks/study:** NSCD disabled for shadow DB; template dispatches across NSS modules.

### `sources/base-system/glibc/nss/getspent_r.c`
- **Purpose/symbols:** Reentrant shadow enumeration wrapper.
- **Deps/integration/risks/study:** No NSCD; template governs retries and result pointers.

### `sources/base-system/glibc/nss/getspnam.c`
- **Purpose/symbols:** Non-reentrant `getspnam` (shadow by name) wrapper.
- **Deps/integration/risks/study:** No NSCD; template defines static-storage behavior.

### `sources/base-system/glibc/nss/getspnam_r.c`
- **Purpose/symbols:** Reentrant `getspnam_r` wrapper.
- **Deps/integration/risks/study:** No NSCD; template defines buffer contract.

### `sources/base-system/glibc/nss/getsrvbynm.c`
- **Purpose/symbols:** Non-reentrant `getservbyname` wrapper (`name`,`proto`), DB `services`, `BUFLEN=1024`.
- **Deps/integration/risks/study:** Uses `getXXbyYY.c`; protocol filtering behavior is backend-specific.

### `sources/base-system/glibc/nss/getsrvbynm_r.c`
- **Purpose/symbols:** Reentrant `getservbyname_r` wrapper.
- **Deps/integration/risks/study:** Template `getXXbyYY_r.c`; caller handles `ERANGE`.

### `sources/base-system/glibc/nss/getsrvbypt.c`
- **Purpose/symbols:** Non-reentrant `getservbyport` wrapper (`port`,`proto`).
- **Deps/integration/risks/study:** Uses `getXXbyYY.c`; expects caller/backend to use network byte-order conventions consistently.

### `sources/base-system/glibc/nss/getsrvbypt_r.c`
- **Purpose/symbols:** Reentrant `getservbyport_r` wrapper.
- **Deps/integration/risks/study:** Template-based; same byte-order caveat applies across modules.

### `sources/base-system/glibc/nss/grp-lookup.c`
- **Purpose/symbols:** Selects NSS database `group` and includes generic `XXX-lookup.c`.
- **Deps/integration/risks/study:** Pure dispatch glue; study `XXX-lookup.c` for lookup loop semantics.

### `sources/base-system/glibc/nss/grp-merge.c`
- **Purpose/symbols:** Implements `__copy_grp` and `__merge_grp` for merging group member lists across NSS sources; uses `BUFCHECK`, pointer alignment, member-count footer.
- **Deps/integration/risks/study:** Depends on `grp-merge.h`, `struct group`, malloc/free. Risks: buffer arithmetic/alignment correctness, duplicate members not deduplicated in merge path, strict dependence on stored trailer layout.

### `sources/base-system/glibc/nss/grp-merge.h`
- **Purpose/symbols:** Declares `__copy_grp` and `__merge_grp` internal APIs.
- **Deps/integration/risks/study:** Contract requires caller-managed buffers and freeing policy awareness; mismatch with implementation layout would corrupt entries.

### `sources/base-system/glibc/nss/grp.h`
- **Purpose/symbols:** Public `<grp.h>` ABI: `struct group`, classic and `_r` group APIs, `NSS_BUFLEN_GROUP`, supplemental APIs (`setgroups`, `getgrouplist`, `initgroups`).
- **Deps/integration/risks/study:** Feature-test-macro gated exposure (`__USE_MISC`, `__USE_POSIX`, etc.). Study cancellation-point comments and attribute annotations.

### `sources/base-system/glibc/nss/gshadow.h`
- **Purpose/symbols:** Public gshadow API (`struct sgrp`, `GSHADOW` path, get/set/end/fget/sget/put + `_r` variants).
- **Deps/integration/risks/study:** Non-POSIX extension surface; multiple list fields (`sg_adm`, `sg_mem`) require careful parser/writer symmetry.

### `sources/base-system/glibc/nss/hosts-lookup.c`
- **Purpose/symbols:** Defines `DATABASE_NAME hosts` and includes generic lookup glue.
- **Deps/integration/risks/study:** Integration with host resolution NSS chain; detailed logic in `XXX-lookup.c` and backend modules.

### `sources/base-system/glibc/nss/initgroups-fallback.c`
- **Purpose/symbols:** Compatibility fallback when `initgroups_dyn` is absent; iterates `getgrent_r`, scans `gr_mem`, grows gid list with `realloc`.
- **Deps/integration/risks/study:** Uses NSS function lookup, scratch_buffer, errno/status handling. Risks: O(n*m) scans, duplicate checking cost, partial failure paths return current partial list.

### `sources/base-system/glibc/nss/initgroups.c`
- **Purpose/symbols:** Core `getgrouplist`/`initgroups`; orchestrates NSS `initgroups` vs `group` database usage, nscd fast path, duplicate removal, kernel `setgroups`.
- **Deps/integration/risks/study:** Depends on `nsswitch`, nscd client/proto, fallback module, sysconf limits. Noted in-code TODO about `getgrouplist` buffer semantics is a known design caveat.

### `sources/base-system/glibc/nss/key-lookup.c`
- **Purpose/symbols:** Sets `DATABASE_NAME publickey`; generic lookup inclusion.
- **Deps/integration/risks/study:** Minimal glue; backend and action behavior externalized.

### `sources/base-system/glibc/nss/lckpwdf.c`
- **Purpose/symbols:** Implements `lckpwdf`/`ulckpwdf` using `/etc/.pwd.lock`, `fcntl(F_SETLKW)` with `SIGALRM` timeout, process-global `lock_fd`.
- **Deps/integration/risks/study:** Depends on signal masks/handlers and libc locks. Risks: process-wide static state, non-reentrant behavior expectations, timeout sensitivity.

### `sources/base-system/glibc/nss/makedb.c`
- **Purpose/symbols:** CLI tool building/printing NSS DB files; parses text entries, deduplicates values via `tsearch`, builds hash/key/value tables, writes `nss_db` format.
- **Deps/integration/risks/study:** Heavy deps (`argp`, `search.h`, `writev`, optional SELinux). Risks: large-memory processing for huge inputs, duplicate-key handling policy (warn/skip), correctness tied to hash-table/probing math and file layout offsets.

### `sources/base-system/glibc/nss/netgroup.h`
- **Purpose/symbols:** Internal netgroup state container (`__netgrent`, `name_list`) and internal APIs for set/get/end.
- **Deps/integration/risks/study:** Coupled with NSS netgroup parser/backends; maintains recursion/visited sets to avoid loops.

### `sources/base-system/glibc/nss/netgrp-lookup.c`
- **Purpose/symbols:** Glue for `DATABASE_NAME netgroup`.
- **Deps/integration/risks/study:** Delegates to `XXX-lookup.c`; behavior depends on configured modules.

### `sources/base-system/glibc/nss/network-lookup.c`
- **Purpose/symbols:** Glue for `DATABASE_NAME networks`.
- **Deps/integration/risks/study:** Dispatch semantics in shared lookup template.

### `sources/base-system/glibc/nss/nss.h`
- **Purpose/symbols:** Core NSS interface header: `enum nss_status`, module function typedefs, `NSS_DECLARE_MODULE_FUNCTIONS`, `__nss_configure_lookup`.
- **Deps/integration/risks/study:** Central ABI contract between libc core and NSS modules; any signature mismatch breaks module loading.

### `sources/base-system/glibc/nss/nss_action.c`
- **Purpose/symbols:** Deduplicated allocation/cache for parsed action lists (`__nss_action_allocate`, `__nss_action_freeres`) with global lock.
- **Deps/integration/risks/study:** Integrates parser/database reload path. Risk is intentional non-free until freeres (memory growth bounded by dedup).

### `sources/base-system/glibc/nss/nss_action.h`
- **Purpose/symbols:** Defines `struct nss_action`, bit packing helpers (`nss_action_get/set/set_all`), `nss_action_list` type.
- **Deps/integration/risks/study:** Encodes status→action mapping via packed bits; study `NSS_STATUS_BIAS` correctness when extending statuses.

### `sources/base-system/glibc/nss/nss_action_parse.c`
- **Purpose/symbols:** Parses nsswitch service lines into action lists with optional criteria `[STATUS=ACTION]`, including `!STATUS` inversion and `MERGE`.
- **Deps/integration/risks/study:** Uses dynarray skeleton and module allocation. Risks: strict syntax; parse errors map to `EINVAL`, OOM to `ENOMEM`.

### `sources/base-system/glibc/nss/nss_database.c`
- **Purpose/symbols:** Global mapping of NSS databases to action lists; reloads `/etc/nsswitch.conf`, applies defaults, supports runtime override, fork snapshot helpers.
- **Deps/integration/risks/study:** Depends on file-change detection, atomic flags, module parser. Key risk area: concurrent reload consistency/container-root-change heuristic disables reloads to avoid cross-root inconsistency.

### `sources/base-system/glibc/nss/nss_database.h`
- **Purpose/symbols:** Declares `enum nss_database`, `__nss_database_get` APIs, and fork snapshot structures.
- **Deps/integration/risks/study:** Shared contract between lookup code and database cache; database enum generated from `databases.def`.

### `sources/base-system/glibc/nss/nss_fgetent_r.c`
- **Purpose/symbols:** Generic `fget*ent_r` loop: read line, parse, translate parser result, skip malformed lines.
- **Deps/integration/risks/study:** Uses `__nss_readline`, parser callback, `__nss_parse_line_result`; requires stream locking discipline.

### `sources/base-system/glibc/nss/nss_files_data.c`
- **Purpose/symbols:** Global per-file state for `nss_files` backend (`stream` + lock per DB file), with open/setent/endent helpers.
- **Deps/integration/risks/study:** Uses `allocate_once`; integrates with `_nss_files_*` module functions. Risks: global shared streams per process need correct lock pairing (`open`/`put`).

### `sources/base-system/glibc/nss/nss_files_fopen.c`
- **Purpose/symbols:** Opens NSS files with `"rce"`, enables caller-side locking, validates seekability.
- **Deps/integration/risks/study:** `__fseeko64` probe enforces rewind/retry capability. Non-seekable sources fail with `ESPIPE`.

### `sources/base-system/glibc/nss/nss_files_functions.c`
- **Purpose/symbols:** Fills function-pointer table for built-in `nss_files` module; unsupported functions set to `NULL`.
- **Deps/integration/risks/study:** Used by module loader fast path instead of `dlopen`; ordering must match `function.def`.

### `sources/base-system/glibc/nss/nss_hash.c`
- **Purpose/symbols:** Optimized internal hash `__nss_hash` (sdbm-derived, unrolled loop).
- **Deps/integration/risks/study:** Pure utility used by NSS DB codepaths. Risk mainly maintenance complexity vs readability.

### `sources/base-system/glibc/nss/nss_module.c`
- **Purpose/symbols:** NSS module registry/loader: allocate module objects, built-in `files`/`dns` loaders, dynamic `dlopen`/`dlsym`, function lookup, unload/freeres.
- **Deps/integration/risks/study:** Tight coupling with `nss_database` and `function.def`; uses pointer mangling/demangling and atomics. Risks: complex double-checked locking and error-path subtlety (notably `dlopen` failure handling).

### `sources/base-system/glibc/nss/nss_module.h`
- **Purpose/symbols:** Declares module state, function table structures, and loader/query APIs.
- **Deps/integration/risks/study:** ABI-critical for internal NSS core; array sizing derived from struct layout.

### `sources/base-system/glibc/nss/nss_parse_line_result.c`
- **Purpose/symbols:** Converts parser return codes (`1/0/-1`) into errno semantics, including seek-back on `ERANGE`.
- **Deps/integration/risks/study:** Small but central glue between parser and line reader; assumes parser return-value contract.

### `sources/base-system/glibc/nss/nss_readline.c`
- **Purpose/symbols:** Reads one logical NSS line, trims leading whitespace/comments, detects truncation via sentinel byte, supports retry by seek.
- **Deps/integration/risks/study:** Depends on seekability and unlocked stdio APIs. Risks: small buffers cause repeat `ERANGE`; callers must loop correctly.

### `sources/base-system/glibc/nss/nss_test.h`
- **Purpose/symbols:** Shared test scaffolding/macros for synthetic NSS modules (`test1`,`test2`), helpers for passwd/group comparisons.
- **Deps/integration/risks/study:** Test-only utilities; useful map of expected data shapes and validation patterns.

### `sources/base-system/glibc/nss/nss_test.ver`
- **Purpose/symbols:** Version script exporting `_nss_test1_init_hook` and `_nss_test2_init_hook`.
- **Deps/integration/risks/study:** Required for test module/test binary symbol visibility alignment.

### `sources/base-system/glibc/nss/nss_test1.c`
- **Purpose/symbols:** Generic test NSS provider template implementing passwd/group/shadow/host set/get/end and lookup functions over in-memory tables.
- **Deps/integration/risks/study:** Uses hook-based data injection and `alloc_buffer`. Contains likely intentional/diagnostic quirks (e.g., `getgrnam_r` compares against `pwd_data`), good target for behavioral tests of NSS core robustness.

### `sources/base-system/glibc/nss/nss_test2.c`
- **Purpose/symbols:** Second instance of test provider by redefining `NAME(x)` then including `nss_test1.c`.
- **Deps/integration/risks/study:** Ensures multi-module NSS ordering/merge tests can be run with distinct providers.

### `sources/base-system/glibc/nss/nss_test_errno.c`
- **Purpose/symbols:** Test module to detect errno clobber/constructor effects; implements minimal passwd iteration functions and env-var side effects.
- **Deps/integration/risks/study:** Useful for validating loader/caller errno preservation behavior.

### `sources/base-system/glibc/nss/nss_test_gai_hv2_canonname.c`
- **Purpose/symbols:** Test module exposing only host/canonname paths for `getaddrinfo`-related canonical-name behavior.
- **Deps/integration/risks/study:** Delegates host lookup to `_nss_files_gethostbyname2_r`; canonname path asserts expected query constraints.

### `sources/base-system/glibc/nss/nsswitch.c`
- **Purpose/symbols:** Core lookup iteration helpers `__nss_lookup`, `__nss_next2`, `__nss_lookup_function`.
- **Deps/integration/risks/study:** Bridges action lists to module functions; correctness depends on status/action transitions and module function resolution.

### `sources/base-system/glibc/nss/nsswitch.conf`
- **Purpose/symbols:** Example/default NSS configuration file documenting databases/providers and sample ordering.
- **Deps/integration/risks/study:** Read by `nss_database.c`; operational behavior of all wrappers is policy-driven by this file.

### `sources/base-system/glibc/nss/nsswitch.h`
- **Purpose/symbols:** Internal NSS switch header: `lookup_actions`, dispatch prototypes, DB-index enums (for NSCD), includes module/action/database internals.
- **Deps/integration/risks/study:** Central internal contract; changes ripple through virtually all NSS core code.

### `sources/base-system/glibc/nss/proto-lookup.c`
- **Purpose/symbols:** `DATABASE_NAME protocols` glue for generic lookup generator.
- **Deps/integration/risks/study:** Template-driven behavior; pair with protocol get* wrappers.

### `sources/base-system/glibc/nss/putgrent.c`
- **Purpose/symbols:** Serializes `struct group` to group-file line with validation (`__nss_valid_field`, list checks).
- **Deps/integration/risks/study:** Thread-safe stream lock wrappers; handles `+`/`-` NIS compat format specially. Risk: returns generic `-1` on stream errors.

### `sources/base-system/glibc/nss/putpwent.c`
- **Purpose/symbols:** Serializes `struct passwd` with field validation and GECOS rewrite via `__nss_rewrite_field`.
- **Deps/integration/risks/study:** Ensures invalid GECOS chars are sanitized, not rejected. Integration with compat `+`/`-` syntax preserved.

### `sources/base-system/glibc/nss/putsgent.c`
- **Purpose/symbols:** Writes `struct sgrp` (gshadow) with validation of scalar/list fields.
- **Deps/integration/risks/study:** Uses stream flocking and comma-separated list emission; malformed list pointers are rejected.

### `sources/base-system/glibc/nss/putspent.c`
- **Purpose/symbols:** Writes `struct spwd` shadow entries, emitting empty fields for sentinel `-1`/`~0ul`.
- **Deps/integration/risks/study:** Validation only on name/password fields; caller controls semantics of numeric fields.

### `sources/base-system/glibc/nss/pwd-lookup.c`
- **Purpose/symbols:** `DATABASE_NAME passwd` lookup glue.
- **Deps/integration/risks/study:** Depends on generic `XXX-lookup.c` and config-controlled module chain.

### `sources/base-system/glibc/nss/pwd.h`
- **Purpose/symbols:** Public `<pwd.h>` ABI (`struct passwd`, classic and reentrant APIs, `NSS_BUFLEN_PASSWD`, `getpw` GNU extension).
- **Deps/integration/risks/study:** Feature-test-macro gated symbols; comments note cancellation-point status for many calls.

### `sources/base-system/glibc/nss/rewrite_field.c`
- **Purpose/symbols:** `__nss_rewrite_field` sanitizes invalid NSS field characters by replacing with spaces, optionally allocating rewritten copy.
- **Deps/integration/risks/study:** Shared by writers like `putpwent`; risk is caller forgetting to free `*to_be_freed` when non-NULL.

### `sources/base-system/glibc/nss/rpc-lookup.c`
- **Purpose/symbols:** `DATABASE_NAME rpc` lookup glue.
- **Deps/integration/risks/study:** Delegates to shared lookup template and module actions.

### `sources/base-system/glibc/nss/service-lookup.c`
- **Purpose/symbols:** `DATABASE_NAME services` lookup glue.
- **Deps/integration/risks/study:** Same template-driven dispatch pattern as other `*-lookup.c` files.

### `sources/base-system/glibc/nss/sgetsgent.c`
- **Purpose/symbols:** Thread-safe non-reentrant `sgetsgent`: static buffer grows in chunks, calls `__sgetsgent_r`.
- **Deps/integration/risks/study:** Uses global static state + lock; process-lifetime buffer retained, not per-call freed.

### `sources/base-system/glibc/nss/sgetsgent_r.c`
- **Purpose/symbols:** Reentrant parser for gshadow entry from string; builds parser via `files-parse.c` macros and returns errno-style result.
- **Deps/integration/risks/study:** Handles compat `+/-` shorthand entries; parsing rules tightly bound to macro-generated parser framework.

### `sources/base-system/glibc/nss/sgetspent.c`
- **Purpose/symbols:** Thread-safe non-reentrant `sgetspent` wrapper with growable static buffer and lock.
- **Deps/integration/risks/study:** Same lifetime/serialization tradeoffs as `sgetsgent.c`.

### `sources/base-system/glibc/nss/sgetspent_r.c`
- **Purpose/symbols:** Reentrant parser for shadow line from string using `files-parse.c`; supports old/new shadow field forms and compat `+/-`.
- **Deps/integration/risks/study:** Buffer-copy then parse model; strict truncation check returns `ERANGE`.

### `sources/base-system/glibc/nss/sgrp-lookup.c`
- **Purpose/symbols:** `DATABASE_NAME gshadow` lookup glue.
- **Deps/integration/risks/study:** Generic `XXX-lookup.c` integration point for shadow-group NSS module chain.

### `sources/base-system/glibc/nss/shadow.h`
- **Purpose/symbols:** Public shadow API: `struct spwd`, path macro `SHADOW`, get/set/end/sget/fget/put plus `_r`, lock APIs `lckpwdf`/`ulckpwdf`.
- **Deps/integration/risks/study:** Non-POSIX extension surface with privileged-data semantics.

### `sources/base-system/glibc/nss/simple-nss-hash.h`
- **Purpose/symbols:** Simple reference implementation `__simple_nss_hash` for testing/benchmarking against optimized hash.
- **Deps/integration/risks/study:** Test helper only; useful for correctness/perf comparisons.

### `sources/base-system/glibc/nss/spwd-lookup.c`
- **Purpose/symbols:** `DATABASE_NAME shadow` lookup glue.
- **Deps/integration/risks/study:** Uses generic lookup template; runtime policy from `shadow:` nsswitch entry.

### `sources/base-system/glibc/nss/test-digits-dots.c`
- **Purpose/symbols:** Regression test for BZ #15014: expects `gethostbyname_r("1.2.3.4")` with tiny buffer to return `ERANGE` and `NETDB_INTERNAL`.
- **Deps/integration/risks/study:** Validates digit/dot host fast-path error behavior; integration with support test driver.

