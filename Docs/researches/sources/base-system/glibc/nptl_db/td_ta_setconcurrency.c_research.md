# Research: sources/base-system/glibc/nptl_db/td_ta_setconcurrency.c

Source group: `group-002482-91909ac2a1fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nptl_db/Makefile`
- **Purpose:** Build rules for `nptl_db` (libthread_db) and symbol-consistency test artifacts.
- **Important symbols/config:** `extra-libs=libthread_db`; exported headers `proc_service.h`, `thread_db.h`, `sys/procfs.h`; routine list in `libthread_db-routines`; `libthread_db.so-no-z-defs=yes`; `libthread_db.so-no-dt-relr=yes` hack.
- **Dependencies:** glibc top-level `Makeconfig`/`Rules`; awk scripts (`db-symbols.awk`, `scripts/abilist.awk`); generated `libc.dynsym`.
- **Integration role:** Wires library composition plus `db-symbols.out` test to ensure required private libc/pthread symbols remain available.
- **Risks:** DT_RELR disable is explicitly temporary/hacky; symbol test relies on build-time ABI list generation.
- **Study notes:** Start here to map which C files are exported API surface and which checks gate ABI compatibility.

### `sources/base-system/glibc/nptl_db/Versions`
- **Purpose:** Symbol version script for `libthread_db`.
- **Important symbols/config:** Base version `GLIBC_2.1.3` with most `td_*`; later adds `td_symbol_list` (2.2.3), `td_thr_tls_get_addr` (2.3), `td_thr_tlsbase` (2.3.3).
- **Dependencies:** Linker versioning machinery.
- **Integration role:** Preserves ABI compatibility for debuggers expecting historic `libthread_db` symbol versions.
- **Risks:** Any change to exported symbols/version blocks is ABI-sensitive.
- **Study notes:** Correlate this file with `libthread_db-routines` and implementations to detect missing exports.

### `sources/base-system/glibc/nptl_db/db-symbols.awk`
- **Purpose:** Validate that symbols referenced by `td_symbol_list` exist in `GLIBC_PRIVATE` abilist.
- **Important symbols/config:** Populates `required[]` and `th_unique[]` via macro-inclusion of `db-symbols.h`; checks at least one `th_unique` strategy symbol exists.
- **Dependencies:** `db-symbols.h` macro expansion; input from private symbol list.
- **Integration role:** Build-time guard preventing silent debugger/runtime protocol breakage.
- **Risks:** Only checks presence, not semantic correctness/offset correctness.
- **Study notes:** Useful for understanding which private symbols are mandatory vs alternative (`th_unique`) options.

### `sources/base-system/glibc/nptl_db/db-symbols.h`
- **Purpose:** Central symbol-list generator used by both runtime lookup tables and awk validation.
- **Important symbols/config:** Macro API (`DB_STRUCT`, `DB_STRUCT_FIELD`, `DB_SYMBOL`, `DB_FUNCTION`, `DB_VARIABLE`), inclusion of `structs.def`, explicit `TH_UNIQUE` variants.
- **Dependencies:** `structs.def` as canonical schema.
- **Integration role:** Single source of truth for symbol names/descriptor names across C and awk consumers.
- **Risks:** Macro misuse can desynchronize symbol indices/names with runtime expectations.
- **Study notes:** Read with `thread_dbP.h` enum generation to understand `SYM_*` mapping.

### `sources/base-system/glibc/nptl_db/db_info.c`
- **Purpose:** Defines “magic” metadata symbols in libpthread/libc for libthread_db to introspect layout/offsets.
- **Important symbols/config:** `DB_DEFINE_DESC` descriptors; generated `_thread_db_sizeof_*` and `_thread_db_*_*`; TLS-specific handling (`TLS_TCB_AT_TP`, `TLS_DTV_AT_TP`, `DB_THREAD_SELF`).
- **Dependencies:** Internal types (`pthread`, `rtld_global`, `dtv`, etc.), `structs.def`, architecture TLS headers.
- **Integration role:** Producer side of debugger protocol; libthread_db reads these descriptors from inferior process memory.
- **Risks:** Struct layout or TLS-model drift breaks debugger reads; architecture conditionals are delicate.
- **Study notes:** This is the counterpart to fetch helpers in `fetch-value.c`.

### `sources/base-system/glibc/nptl_db/fetch-value.c`
- **Purpose:** Core typed field/value fetch/store engine for inferior and local copies, including endianness handling.
- **Important symbols/config:** `_td_check_sizeof`, `_td_locate_field`, `_td_fetch_value`, `_td_store_value`, local variants; descriptor interpretation (`size/nelem/offset`).
- **Dependencies:** `ps_pdread/ps_pdwrite`, `td_lookup`, descriptor macros.
- **Integration role:** Backbone used by most `DB_GET_*` / `DB_PUT_*` macros.
- **Risks:** Descriptor corruption/byte-order mismatch yields `TD_DBERR`; bounds check uses `TD_NOAPLIC` sentinel behavior.
- **Study notes:** Critical for debugging almost any libthread_db malfunction.

### `sources/base-system/glibc/nptl_db/shlib-versions`
- **Purpose:** Shared library SONAME version mapping.
- **Important symbols/config:** `libthread_db=1`.
- **Dependencies:** glibc shlib version framework.
- **Integration role:** Controls runtime linker ABI versioning for libthread_db.
- **Risks:** SONAME bump impacts debugger/tool compatibility.
- **Study notes:** Distinct from symbol versioning in `Versions`.

### `sources/base-system/glibc/nptl_db/structs.def`
- **Purpose:** Canonical schema of inspected runtime types/fields/symbols.
- **Important symbols/config:** Lists pthread fields, event buffers, key structures, TLS/rtld fields, global variables; macro indirection for libc/shared/static contexts (`DB_RTLD_GLOBAL_FIELD`, `DB_MAIN_*`).
- **Dependencies:** Preprocessor context (`IS_IN(libc)`, `SHARED`, TLS macros).
- **Integration role:** Generates symbol enums, descriptor definitions, lookup tables, and checks across multiple files.
- **Risks:** Any schema change requires synchronized producer (`db_info.c`) and consumer (`thread_dbP.h`-based accesses).
- **Study notes:** Treat as protocol definition between inferior and debugger library.

### `sources/base-system/glibc/nptl_db/td_init.c`
- **Purpose:** Library init entrypoint plus helper caching `_rtld_global` address.
- **Important symbols/config:** `td_init` (currently trivial), `__td_ta_rtld_global` cache with failure sentinel `(void*)-1`.
- **Dependencies:** `DB_GET_VALUE` on `__nptl_rtld_global`.
- **Integration role:** Enables rtld-global-based access paths used elsewhere.
- **Risks:** Cached failure may mask late symbol availability changes.
- **Study notes:** `td_init` is mostly placeholder; helper is operationally important.

### `sources/base-system/glibc/nptl_db/td_log.c`
- **Purpose:** Historical/deprecated API compatibility stub.
- **Important symbols/config:** `td_log` returns `TD_OK` no-op.
- **Dependencies:** none beyond logging macro.
- **Integration role:** Keeps Sun-derived API surface intact.
- **Risks:** Callers expecting real logging get nothing.
- **Study notes:** Safe to ignore for logic flow.

### `sources/base-system/glibc/nptl_db/td_symbol_list.c`
- **Purpose:** Exposes symbol-name array and indexed lookup helper.
- **Important symbols/config:** `symbol_list_arr[]` generated from `db-symbols.h`; `td_symbol_list`; `td_mod_lookup`.
- **Dependencies:** `ps_pglobal_lookup`, `SYM_*` enum bounds.
- **Integration role:** Centralizes symbol resolution for all `td_lookup`-based operations.
- **Risks:** Index/name mismatch would break every symbol fetch.
- **Study notes:** Pair with `thread_dbP.h` enum generation.

### `sources/base-system/glibc/nptl_db/td_ta_clear_event.c`
- **Purpose:** Clear process-wide event mask bits in inferior `__nptl_threads_events`.
- **Important symbols/config:** Iterates `TD_EVENTSIZE`; handles `TD_NOAPLIC` for short masks; returns `TD_NOEVENT` if caller requested unsupported bits.
- **Dependencies:** `DB_GET_SYMBOL`, struct copy/read-modify-write helpers.
- **Integration role:** Process-level event filtering for debugger notifications.
- **Risks:** Concurrent inferior updates can race with read-modify-write pattern.
- **Study notes:** Symmetric with `td_ta_set_event.c`.

### `sources/base-system/glibc/nptl_db/td_ta_delete.c`
- **Purpose:** Detach and free `td_thragent_t`.
- **Important symbols/config:** `ta_ok` validation; remove from `__td_agent_list`; `free`.
- **Dependencies:** list utilities.
- **Integration role:** Lifecycle cleanup for agent handles.
- **Risks:** Double-delete or stale external thread handles after free.
- **Study notes:** `ta_ok` list membership is core safety mechanism.

### `sources/base-system/glibc/nptl_db/td_ta_enable_stats.c`
- **Purpose:** API stub for enabling stats.
- **Important symbols/config:** Validates TA; ignores `enable`; returns `TD_OK`.
- **Dependencies:** `ta_ok`.
- **Integration role:** Maintains API contract without implementation.
- **Risks:** Misleads consumers expecting real statistics toggling.
- **Study notes:** See also `td_ta_get_stats`/`td_ta_reset_stats` stubs.

### `sources/base-system/glibc/nptl_db/td_ta_event_addr.c`
- **Purpose:** Resolve breakpoint addresses for create/death thread events.
- **Important symbols/config:** Maps `TD_CREATE`→`__nptl_create_event`, `TD_DEATH`→`__nptl_death_event`; fills `td_notify_t` as `NOTIFY_BPT`.
- **Dependencies:** symbol lookup macros.
- **Integration role:** Allows debugger to set event breakpoints in inferior.
- **Risks:** Only two events supported; others return `TD_NOEVENT`.
- **Study notes:** Event delivery also depends on mask APIs and event buffer handling.

### `sources/base-system/glibc/nptl_db/td_ta_event_getmsg.c`
- **Purpose:** Pop next pending process-wide event message.
- **Important symbols/config:** Uses `__nptl_last_event` linked list; static `td_thrhandle_t th`; clears consumed eventbuf and updates list pointers.
- **Dependencies:** pthread eventbuf/nextevent layout descriptors.
- **Integration role:** Main queue-consumption path for process-wide event polling.
- **Risks:** Static `th` is non-thread-safe; list manipulations are fragile if corrupted.
- **Study notes:** Compare with per-thread variant `td_thr_event_getmsg`.

### `sources/base-system/glibc/nptl_db/td_ta_get_nthreads.c`
- **Purpose:** Return inferior thread count.
- **Important symbols/config:** Reads `__nptl_nthreads` via `DB_GET_VALUE`.
- **Dependencies:** symbol/descriptor availability.
- **Integration role:** Lightweight process thread-count query.
- **Risks:** Snapshot value may race with thread creation/destruction.
- **Study notes:** Useful sanity check before/after iteration.

### `sources/base-system/glibc/nptl_db/td_ta_get_ph.c`
- **Purpose:** Expose underlying `ps_prochandle`.
- **Important symbols/config:** Copies `ta->ph` after `ta_ok`.
- **Dependencies:** none beyond agent validity.
- **Integration role:** API bridge for clients needing process-service handle.
- **Risks:** Caller can retain stale handle beyond TA lifetime.
- **Study notes:** Simple accessor.

### `sources/base-system/glibc/nptl_db/td_ta_get_stats.c`
- **Purpose:** Stats retrieval stub.
- **Important symbols/config:** TA validation only; returns `TD_OK` without filling meaningful data.
- **Dependencies:** `ta_ok`.
- **Integration role:** Placeholder API compatibility.
- **Risks:** Consumer may interpret uninitialized `statsp` unless they zero it.
- **Study notes:** Treat stats APIs as largely nonfunctional in this implementation.

### `sources/base-system/glibc/nptl_db/td_ta_map_id2thr.c`
- **Purpose:** Convert `pthread_t` to `td_thrhandle_t`.
- **Important symbols/config:** Direct cast of `pthread_t` into `th_unique`.
- **Dependencies:** assumption that `pthread_t` corresponds to internal descriptor reference.
- **Integration role:** Entry path from API-level thread ID to internal handle.
- **Risks:** ABI assumptions about `pthread_t` representation.
- **Study notes:** Validation should follow via `td_thr_validate`.

### `sources/base-system/glibc/nptl_db/td_ta_map_lwp2thr.c`
- **Purpose:** Map LWP ID to thread handle (`th_unique`) using arch-specific strategy metadata.
- **Important symbols/config:** `__td_ta_lookup_th_unique` with modes: register, register+thread_area, const_thread_area; caches mode in TA.
- **Dependencies:** proc_service hooks `ps_lgetregs`, optional `ps_get_thread_area`; `TH_UNIQUE` symbols/descriptors.
- **Integration role:** Critical for debugger stop-on-LWP to recover pthread descriptor.
- **Risks:** Pre-init fake main-thread handling; architecture/register descriptor correctness required.
- **Study notes:** One of the most platform-sensitive files.

### `sources/base-system/glibc/nptl_db/td_ta_new.c`
- **Purpose:** Attach to process and create thread-agent object.
- **Important symbols/config:** Version handshake via `__nptl_version` against compile-time `VERSION`; allocates zeroed TA; inserts into global list.
- **Dependencies:** `td_lookup`, `ps_pdread`, list API.
- **Integration role:** Mandatory entrypoint before most operations.
- **Risks:** Version mismatch returns `TD_VERSION`; TA lifecycle tied to global list integrity.
- **Study notes:** Follow with `td_ta_delete`.

### `sources/base-system/glibc/nptl_db/td_ta_reset_stats.c`
- **Purpose:** Stats reset stub.
- **Important symbols/config:** TA validation only.
- **Dependencies:** none beyond `ta_ok`.
- **Integration role:** API compatibility.
- **Risks:** No actual state reset performed.
- **Study notes:** Same caveat as other stats stubs.

### `sources/base-system/glibc/nptl_db/td_ta_set_event.c`
- **Purpose:** Set process-wide event mask bits.
- **Important symbols/config:** Bitwise OR over `TD_EVENTSIZE`; `TD_NOAPLIC`/`TD_NOEVENT` handling.
- **Dependencies:** same data path as clear variant.
- **Integration role:** Enables event classes globally for inferior thread runtime.
- **Risks:** Read-modify-write races.
- **Study notes:** Mirror of `td_ta_clear_event`.

### `sources/base-system/glibc/nptl_db/td_ta_setconcurrency.c`
- **Purpose:** API endpoint for POSIX concurrency hint.
- **Important symbols/config:** Always returns `TD_NOCAPAB`.
- **Dependencies:** TA validation.
- **Integration role:** Explicitly unsupported behavior in this implementation.
- **Risks:** Tools expecting functional concurrency tuning will fail gracefully only if checking return code.
- **Study notes:** Intentional non-implementation.

### `sources/base-system/glibc/nptl_db/td_ta_thr_iter.c`
- **Purpose:** Iterate all threads across user-stack and impl-stack lists.
- **Important symbols/config:** `iterate_thread_list`; early-init fake main-thread handle (`th_unique=NULL`); priority filter using `schedpolicy/schedparam`.
- **Dependencies:** `__td_ta_stack_user`, `__td_ta_stack_used`, pthread/list descriptors, proc reads.
- **Integration role:** Core enumeration path used by debuggers.
- **Risks:** State filter mostly unimplemented (`state != ANY` short-circuits); list corruption can yield `TD_DBERR`.
- **Study notes:** High-value for understanding traversal and fake-handle behavior.

### `sources/base-system/glibc/nptl_db/td_ta_tsd_iter.c`
- **Purpose:** Iterate process-wide key metadata (allocated TLS keys and destructors).
- **Important symbols/config:** Reads full `__pthread_keys` array; checks key active bit (`seq & 1`); callback on each active key.
- **Dependencies:** key descriptor metadata from `_td_locate_field`; inferior memory bulk read.
- **Integration role:** Introspection of key registry, not per-thread values.
- **Risks:** Size computation uses descriptor fields; malformed descriptors could mis-size copy.
- **Study notes:** Complementary to per-thread `td_thr_tsd`.

### `sources/base-system/glibc/nptl_db/td_thr_clear_event.c`
- **Purpose:** Clear per-thread event mask bits.
- **Important symbols/config:** Operates on `pthread.eventbuf_eventmask`; same loop/error pattern as TA-level clear.
- **Dependencies:** valid `td_thrhandle_t`, pthread descriptors.
- **Integration role:** Fine-grained event control per thread.
- **Risks:** No explicit handle validation here; assumes caller-supplied handle is valid.
- **Study notes:** Pair with `td_thr_set_event`.

### `sources/base-system/glibc/nptl_db/td_thr_dbresume.c`
- **Purpose:** Resume-thread API stub.
- **Important symbols/config:** always `TD_NOCAPAB`.
- **Dependencies:** none.
- **Integration role:** ABI placeholder.
- **Risks:** Debuggers depending on this API must fallback to other mechanisms.
- **Study notes:** Same for `td_thr_dbsuspend`.

### `sources/base-system/glibc/nptl_db/td_thr_dbsuspend.c`
- **Purpose:** Suspend-thread API stub.
- **Important symbols/config:** always `TD_NOCAPAB`.
- **Dependencies:** none.
- **Integration role:** ABI placeholder.
- **Risks:** No direct suspend support through libthread_db.
- **Study notes:** Suspend/resume is intentionally not implemented here.

### `sources/base-system/glibc/nptl_db/td_thr_event_enable.c`
- **Purpose:** Toggle per-thread event reporting flag (`report_events`) and initial-thread fallback flag.
- **Important symbols/config:** Writes `pthread.report_events` when `th_unique!=NULL`; always writes `__nptl_initial_report_events`.
- **Dependencies:** thread/global write helpers.
- **Integration role:** Bridges initialization window before main thread descriptor is fully ready.
- **Risks:** Assumes writing global fallback is harmless for all threads.
- **Study notes:** Important for early process attach behavior.

### `sources/base-system/glibc/nptl_db/td_thr_event_getmsg.c`
- **Purpose:** Pop event message for a specific thread and splice it from global event chain.
- **Important symbols/config:** Reads `pthread.eventbuf`; clears buffer; traverses `__nptl_last_event` chain via `nextevent`; uses `_td_store_value` for pointer-field patching.
- **Dependencies:** event list invariants, descriptor cache.
- **Integration role:** Per-thread event consumption and chain maintenance.
- **Risks:** Chain-walk appears to read `nextevent` from `th->th_unique` each loop (subtle fragility); list corruption paths return `TD_DBERR`.
- **Study notes:** Compare carefully with process-level variant for consistency.

### `sources/base-system/glibc/nptl_db/td_thr_get_info.c`
- **Purpose:** Populate `td_thrinfo_t` from thread descriptor.
- **Important symbols/config:** Handles fake pre-init main thread (`th_unique==NULL`); computes state from `cancelhandling` bits; fills priority/events/startfunc/TID/LWP.
- **Dependencies:** pthread descriptor fields, `ps_getpid`.
- **Integration role:** Main metadata query API for debugger thread views.
- **Risks:** State mapping is coarse (`ACTIVE/ZOMBIE/UNKNOWN`); relies on internal bitmasks.
- **Study notes:** Good reference for semantics of `th_unique==NULL` special case.

### `sources/base-system/glibc/nptl_db/td_thr_getfpregs.c`
- **Purpose:** Fetch FP registers for thread.
- **Important symbols/config:** pre-init main thread uses PID directly; terminated threads return zeroed register set.
- **Dependencies:** `ps_lgetfpregs`, `cancelhandling`, `tid`.
- **Integration role:** Register introspection path.
- **Risks:** Zeroing terminated thread registers may hide historical state.
- **Study notes:** Symmetric patterns with general-register get/set functions.

### `sources/base-system/glibc/nptl_db/td_thr_getgregs.c`
- **Purpose:** Fetch general registers for thread.
- **Important symbols/config:** Same control flow as FP version using `ps_lgetregs`.
- **Dependencies:** proc_service register API.
- **Integration role:** Core debugger register read.
- **Risks:** Same terminated-thread behavior and race sensitivity on `tid`.
- **Study notes:** Baseline for architecture-dependent register integrations.

### `sources/base-system/glibc/nptl_db/td_thr_getxregs.c`
- **Purpose:** Extra-register read API stub.
- **Important symbols/config:** always `TD_NOXREGS`.
- **Dependencies:** none.
- **Integration role:** Indicates unsupported extra register set.
- **Risks:** Callers must fallback gracefully.
- **Study notes:** Pair with `td_thr_getxregsize`/`td_thr_setxregs`.

### `sources/base-system/glibc/nptl_db/td_thr_getxregsize.c`
- **Purpose:** Extra-register size query stub.
- **Important symbols/config:** always `TD_NOXREGS`.
- **Dependencies:** none.
- **Integration role:** Unsupported capability signal.
- **Risks:** none beyond feature absence.
- **Study notes:** consistent with xregs stubs.

### `sources/base-system/glibc/nptl_db/td_thr_set_event.c`
- **Purpose:** Set per-thread event mask bits.
- **Important symbols/config:** Bitwise OR loop over `event_bits`, short-mask handling like other event-mask setters.
- **Dependencies:** thread event mask field descriptors.
- **Integration role:** Thread-scoped event enablement.
- **Risks:** Concurrent inferior writes can race.
- **Study notes:** Mirror of `td_thr_clear_event`.

### `sources/base-system/glibc/nptl_db/td_thr_setfpregs.c`
- **Purpose:** Set FP registers for thread.
- **Important symbols/config:** pre-init main-thread special case via PID; skips writes for terminated threads.
- **Dependencies:** `ps_lsetfpregs`, `tid`, termination bits.
- **Integration role:** Register mutation support for debuggers.
- **Risks:** Races if thread exits between checks and write.
- **Study notes:** Check return paths for debugger error handling.

### `sources/base-system/glibc/nptl_db/td_thr_setgregs.c`
- **Purpose:** Set general registers.
- **Important symbols/config:** Same shape as FP setter; uses `ps_lsetregs`.
- **Dependencies:** proc_service write callback.
- **Integration role:** General register mutation API.
- **Risks:** Same TOCTOU race around termination.
- **Study notes:** Uses pointer arithmetic idiom `tid - (psaddr_t)0` for cast normalization.

### `sources/base-system/glibc/nptl_db/td_thr_setprio.c`
- **Purpose:** Thread priority set API stub.
- **Important symbols/config:** logs and returns `TD_OK` without action.
- **Dependencies:** none.
- **Integration role:** Compatibility placeholder.
- **Risks:** Silent no-op can mislead clients.
- **Study notes:** One of several “accepted but unimplemented” calls.

### `sources/base-system/glibc/nptl_db/td_thr_setsigpending.c`
- **Purpose:** Signal-pending API stub.
- **Important symbols/config:** returns `TD_OK` no-op.
- **Dependencies:** none.
- **Integration role:** Placeholder API.
- **Risks:** Caller may assume signal was queued.
- **Study notes:** Requires external mechanism if behavior needed.

### `sources/base-system/glibc/nptl_db/td_thr_setxregs.c`
- **Purpose:** Extra-register write API stub.
- **Important symbols/config:** always `TD_NOXREGS`.
- **Dependencies:** none.
- **Integration role:** Unsupported feature indicator.
- **Risks:** none beyond lack of capability.
- **Study notes:** consistent xregs story.

### `sources/base-system/glibc/nptl_db/td_thr_sigsetmask.c`
- **Purpose:** Signal-mask set API stub.
- **Important symbols/config:** returns `TD_OK` no-op.
- **Dependencies:** none.
- **Integration role:** Compatibility surface only.
- **Risks:** Silent no-op semantics.
- **Study notes:** audit clients for return-code-only checks.

### `sources/base-system/glibc/nptl_db/td_thr_tls_get_addr.c`
- **Purpose:** Compute thread-local variable address from module `link_map` + offset.
- **Important symbols/config:** reads `link_map.l_tls_modid`; delegates to `td_thr_tlsbase`; maps `TD_NOCAPAB`→`TD_NOAPLIC`.
- **Dependencies:** TLS descriptor and `td_thr_tlsbase`.
- **Integration role:** Public TLS address API for debuggers.
- **Risks:** Depends on accurate module ID and TLS base resolution.
- **Study notes:** Thin wrapper; core logic in `td_thr_tlsbase.c`.

### `sources/base-system/glibc/nptl_db/td_thr_tlsbase.c`
- **Purpose:** Resolve per-thread TLS block base for a module ID.
- **Important symbols/config:** walks `dtv_slotinfo_list`; checks DTV generation vs module generation; static TLS fallback using `l_tls_offset`; handles pre-init main-thread fake handle.
- **Dependencies:** rtld global access (`__td_ta_rtld_global`), `dtv`/`dtv_slotinfo`/`link_map` layouts, TLS model macros.
- **Integration role:** Most complex TLS introspection primitive used by TLS APIs/debuggers.
- **Risks:** High sensitivity to loader/TLS internals and architecture macros; early-init path may yield bogus results if thread register garbage.
- **Study notes:** Key file for any TLS debugging incompatibility.

### `sources/base-system/glibc/nptl_db/td_thr_tsd.c`
- **Purpose:** Fetch per-thread specific-data value for one key.
- **Important symbols/config:** validates key active bit and sequence match; 2-level key table indexing using `PTHREAD_KEY_2NDLEVEL_SIZE` metadata; returns `TD_NOTSD` when unset/stale.
- **Dependencies:** `__pthread_keys`, `pthread.specific`, key structs/descriptors.
- **Integration role:** Thread-specific data introspection API.
- **Risks:** Requires consistent key sequence logic; stale sequence implies key reused.
- **Study notes:** Good example of mixed global key metadata + per-thread storage validation.

### `sources/base-system/glibc/nptl_db/td_thr_validate.c`
- **Purpose:** Validate whether a `td_thrhandle_t` still corresponds to a live known thread descriptor.
- **Important symbols/config:** helpers `__td_ta_stack_user`, `__td_ta_stack_used`; list traversal in `check_thread_list`; special acceptance of `th_unique==NULL` during pre-init.
- **Dependencies:** rtld/global variable fallback for stack lists.
- **Integration role:** Safety check used to detect stale handles.
- **Risks:** Relies on list integrity; uninitialized state detection is heuristic (`next==NULL`).
- **Study notes:** Central for understanding handle validity model.

### `sources/base-system/glibc/nptl_db/thread_dbP.h`
- **Purpose:** Private core header defining data model, symbol indices, cache structure, and accessor macros.
- **Important symbols/config:** `SYM_*` enum auto-generated from `structs.def`; `td_thragent` cache fields; `DB_GET_*`/`DB_PUT_*` macros; descriptor format; `ta_ok`; lookup wrappers; declarations of internal helpers.
- **Dependencies:** proc_service/thread_db public headers, glibc internals (`pthreadP.h`, `list.h`), `structs.def`.
- **Integration role:** Internal protocol and abstraction layer every source file relies on.
- **Risks:** Macro-heavy code can obscure control flow and error paths; enum/schema drift would be catastrophic.
- **Study notes:** Read this first when tracing any `td_*` implementation; it defines almost all idioms and invariants.

