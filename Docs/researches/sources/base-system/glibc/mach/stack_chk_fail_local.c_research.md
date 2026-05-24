# Research: sources/base-system/glibc/mach/stack_chk_fail_local.c

Source group: `group-002406-8d3224d386ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/mach/Machrules`
- **Purpose:** Shared make logic for generating Mach MiG user/server stubs, merged headers, and optional interface library artifacts inside glibc.
- **Key symbols/config:** `user-interfaces`, `server-interfaces`, `interface-library`, `MIGFLAGS`, `migdefines`, `migheaderpipe`, `.ir/.ustamp/.udeps` pipeline, and `transform-user-stub`.
- **Dependencies/integration:** Included by `mach/Makefile`; uses `MIG`, `AWK`, `CC -M`, `sed`, and glibc `../Makeconfig`/`../Rules`; produces `RPC_*.c`, `*_server.c/h`, merged `.h`.
- **Risks/study notes:** Highly implicit/brittle GNU make metaprogramming; dependency bootstrapping (`no_deps`) is easy to break; unusual filename-pattern hack (`R%C_*.c`) avoids accidental pattern matches.

## `sources/base-system/glibc/mach/Makefile`
- **Purpose:** Main build description for the `mach` subdir: Mach headers, routines, generated syscalls, MiG stubs, shortcuts, and error tables.
- **Key symbols/config:** `interface-library := libmachuser`, `user-interfaces`, `server-interfaces`, `mach-syscalls.mk`, `mach-shortcuts`, per-object `CFLAGS-*` stack-protector disables.
- **Dependencies/integration:** Includes `Machrules`; generates syscall wrappers from `<mach/syscall_sw.h>` + `syscalls.awk`; generates shortcut wrappers with `shortcut.awk`; builds `errsystems.c` via `errsystems.awk` and `err_*.sub`.
- **Risks/study notes:** Multi-pass generation with `no_deps` fallback can mask partial state; architecture macro mapping (`mach-machine`) and preprocessor extraction are sensitive to header format changes.

## `sources/base-system/glibc/mach/Versions`
- **Purpose:** Symbol version script for Mach-related exports in libc.
- **Key symbols/config:** Public versions `GLIBC_2.0`, `GLIBC_2.2.5`, `GLIBC_2.21`, `GLIBC_2.32`; compatibility block `HURD_CTHREADS_0.3`; internal-only `GLIBC_PRIVATE`.
- **Dependencies/integration:** Controls ABI visibility for Mach messaging, MiG helpers, lock APIs, and task/thread functions.
- **Risks/study notes:** Any symbol movement between version nodes is ABI-sensitive; `GLIBC_PRIVATE` items are internal contracts and must not leak.

## `sources/base-system/glibc/mach/devstream.c`
- **Purpose:** Implements `mach_open_devstream`, exposing a Mach device port as `FILE*` using cookie I/O.
- **Key symbols/config:** `devstream_write/read`, CRLF output translation, CR→LF input translation, input echo, port ref management via `mach_port_mod_refs`/`__mach_port_deallocate`.
- **Dependencies/integration:** Uses `<device/device.h>` RPCs and `_IO_fopencookie`; integrated via declaration in `mach.h` and exported symbol set.
- **Risks/study notes:** Error-to-`errno` mapping assumes Mach return codes are valid errno-like; echoed input may be surprising; partial-write return logic is nontrivial.

## `sources/base-system/glibc/mach/err_boot.sub`
- **Purpose:** Static bootstrap filesystem error-string table.
- **Key symbols/config:** `err_codes_bootstrap_fs[]`, `err_bootstrap_sub[]`.
- **Dependencies/integration:** Included into generated `errsystems.c` by `errsystems.awk`.
- **Risks/study notes:** Legacy static strings; indexing must remain aligned with numeric subsystem codes.

## `sources/base-system/glibc/mach/err_ipc.sub`
- **Purpose:** Legacy IPC error tables (send/receive/MIG).
- **Key symbols/config:** `err_codes_send`, `err_codes_rcv`, `err_codes_mig`, grouped in `err_ipc_sub`.
- **Dependencies/integration:** Fed into `__mach_error_systems` generation; used by `mach_error_string*`.
- **Risks/study notes:** Uses historical negative-code conventions documented in comments; compat mapping in `error_compat.c` must stay consistent.

## `sources/base-system/glibc/mach/err_kern.sub`
- **Purpose:** Error strings for kernel/device/unix subsystems.
- **Key symbols/config:** `err_codes_kern`, `err_codes_device`, `err_codes_unix`, `err_kern_sub`.
- **Dependencies/integration:** Consumed by generated error-system table; linked to `KERN_DEVICE_MOD` in `errorlib.h`.
- **Risks/study notes:** Table completeness/index order is critical; contains placeholder/unknown entries (`NO_SUCH_ERROR`, explicit unknown text).

## `sources/base-system/glibc/mach/err_mach.sub`
- **Purpose:** New Mach IPC-era send/receive/MIG error tables.
- **Key symbols/config:** `err_codes_mach_send/rcv/mig`, `err_mach_ipc_sub`.
- **Dependencies/integration:** Referenced through `MACH_IPC_*_MOD` bases in `errorlib.h`, then via generated `__mach_error_systems`.
- **Risks/study notes:** Coexists with legacy IPC tables (`err_ipc`); compat mapping determines which table users see.

## `sources/base-system/glibc/mach/err_server.sub`
- **Purpose:** Large table set for many historical server subsystems.
- **Key symbols/config:** `err_codes_*` arrays for netname/env_mgr/execd/.../xkernel and `err_server_sub`.
- **Dependencies/integration:** Included into generated error-system registry.
- **Risks/study notes:** Very broad legacy coverage; some typos/old wording preserved for compatibility.

## `sources/base-system/glibc/mach/err_us.sub`
- **Purpose:** Placeholder user-error subsystem.
- **Key symbols/config:** `err_us_sub[] = { {0,0,0} }`.
- **Dependencies/integration:** Included in `errsystems.c` generation for structural completeness.
- **Risks/study notes:** Empty by design; callers must tolerate missing subsystem data.

## `sources/base-system/glibc/mach/error_compat.c`
- **Purpose:** Maps old flat error number ranges to structured modern Mach error fields.
- **Key symbols/config:** `__mach_error_map_compat`, range checks mapping to `IPC_*_MOD`, `SERV_*_MOD`, `KERN_DEVICE_MOD`, `BOOTSTRAP_FS_MOD`.
- **Dependencies/integration:** Called by `mach_error_type`/`mach_error_string_int` before table lookup.
- **Risks/study notes:** Off-by-one/range errors would silently mislabel diagnostics; compatibility behavior is central for old callers.

## `sources/base-system/glibc/mach/errorlib.h`
- **Purpose:** Internal error-library types/macros and subsystem base constants.
- **Key symbols/config:** `struct error_subsystem`, `struct error_system`, `errlib_count`, `NO_SUCH_ERROR`, `errors` alias to `__mach_error_systems`.
- **Dependencies/integration:** Shared by error mapping, string conversion, and generated `errsystems.c`.
- **Risks/study notes:** Macro bases (`*_MOD`) encode system/subsystem bits; must match Mach `<mach/error.h>` layout.

## `sources/base-system/glibc/mach/errstring.c`
- **Purpose:** Implements `mach_error_type`, `mach_error_string`, and internal lookup logic.
- **Key symbols/config:** `mach_error_string_int`, global `mach_error_full_diag`, bounds checks against `errors[]`.
- **Dependencies/integration:** Depends on `__mach_error_map_compat` and generated `__mach_error_systems`.
- **Risks/study notes:** Diagnostic mode toggles return behavior; invalid indices produce fallback strings rather than failures.

## `sources/base-system/glibc/mach/errsystems.awk`
- **Purpose:** Generates C definition of `__mach_error_systems` from included `err_*.sub` fragments.
- **Key symbols/config:** Parses `static ... err_*_sub[]` declarations; emits designated initializer by `err_get_system(err_*)`.
- **Dependencies/integration:** Run from `mach/Makefile` target for `errsystems.c`.
- **Risks/study notes:** Pattern-based parsing is format-sensitive; changes to `err_*.sub` declaration style can break generation.

## `sources/base-system/glibc/mach/lock-intern.h`
- **Purpose:** Internal spinlock/mutex interface with optional extern-inline fast paths.
- **Key symbols/config:** `__spin_lock_t`, `__SPIN_LOCK_INITIALIZER`, `__spin_*` APIs, `struct mutex`, `__mutex_*`.
- **Dependencies/integration:** Uses `lowlevellock.h` primitives when `_LIBC` + extern inlines; user-facing aliases in `spin-lock.h`.
- **Risks/study notes:** ABI/layout of `struct mutex` is compatibility-sensitive for cthreads-style code.

## `sources/base-system/glibc/mach/lowlevellock.h`
- **Purpose:** Mach gsync-based low-level lock primitives and macros.
- **Key symbols/config:** `__lll_lock/trylock/unlock/wait/wake`, `LLL_*` flags, `GSYNC_*` flags, `__gsync_wait_intr`.
- **Dependencies/integration:** Built atop Mach `__gsync_*` traps and `atomic.h`; consumed by lock internals.
- **Risks/study notes:** Macro semantics rely on atomic ordering correctness; contended path and wait/wake flags are kernel-contract sensitive.

## `sources/base-system/glibc/mach/mach.h`
- **Purpose:** Umbrella public Mach header for glibc environment.
- **Key symbols/config:** Includes core Mach types/init/traps, MiG interface headers, shortcut prototypes, msg-server APIs, `mach_open_devstream`, thread setup APIs.
- **Dependencies/integration:** Central include for users and internal files; stitches generated headers (`mach_interface.h`, etc.) with wrappers.
- **Risks/study notes:** Header layering depends on generated files existing; comment notes `mach_setup_thread` is not ABI-call setup safe.

## `sources/base-system/glibc/mach/mach_error.c`
- **Purpose:** Implements `mach_error` printer to `stderr`.
- **Key symbols/config:** Calls `mach_error_string_int`; optionally prefixes with `mach_error_type` and hex code.
- **Dependencies/integration:** Thin frontend over errstring/error tables.
- **Risks/study notes:** Uses fixed local buffer and `sprintf`; legacy API takes mutable `char *str`.

## `sources/base-system/glibc/mach/mach_error.h`
- **Purpose:** Public declarations for Mach error formatting helpers.
- **Key symbols/config:** `mach_error_string`, `mach_error`, `mach_error_type`.
- **Dependencies/integration:** Used by callers needing textual diagnostics for `mach_error_t`.
- **Risks/study notes:** Old-style commentary/prototypes retained for compatibility; `mach_error` parameter constness is legacy.

## `sources/base-system/glibc/mach/mach_init.c`
- **Purpose:** Runtime initialization of cached Mach ports and page size.
- **Key symbols/config:** globals `__mach_task_self_`, `__mach_host_self_`, `__vm_page_size`; `__mach_init`; weak alias `mach_init`.
- **Dependencies/integration:** Calls `__mach_task_self`, `__mach_host_self`, `__mig_init`, and page-size query path (`PAGE_SIZE`/`__host_page_size`/`__vm_statistics`).
- **Risks/study notes:** Fatal `_exit(err)` on setup failure; must run early before code relying on cached globals.

## `sources/base-system/glibc/mach/mach_init.h`
- **Purpose:** Declarations/macros for startup-initialized Mach globals and page helpers.
- **Key symbols/config:** macroized `__mach_task_self()`/`__mach_host_self()`, `__vm_page_size`, `round_page`, `trunc_page`.
- **Dependencies/integration:** Included by `mach.h` and used broadly by Mach runtime code.
- **Risks/study notes:** Macros intentionally prevent lvalue writes (`+ 0` trick); assumes `__vm_page_size` initialized.

## `sources/base-system/glibc/mach/mig-alloc.c`
- **Purpose:** MiG allocator hook.
- **Key symbols/config:** `__mig_allocate` using `__vm_allocate`; weak alias `mig_allocate`.
- **Dependencies/integration:** Called by generated MiG stubs for out-of-line buffer allocation.
- **Risks/study notes:** Failure returns `*addr = 0` without errno/details; callers must check pointer.

## `sources/base-system/glibc/mach/mig-dealloc.c`
- **Purpose:** MiG deallocator hook.
- **Key symbols/config:** `__mig_deallocate`; weak alias `mig_deallocate`.
- **Dependencies/integration:** Complements `__mig_allocate`; used by MiG-generated code.
- **Risks/study notes:** Ignores deallocation errors intentionally.

## `sources/base-system/glibc/mach/mig-reply.c`
- **Purpose:** MiG reply-port lifecycle support.
- **Key symbols/config:** static `reply_port`; `__mig_get_reply_port`, `__mig_dealloc_reply_port`, `__mig_init`.
- **Dependencies/integration:** Used by MiG stubs; initialized from `mach_init`.
- **Risks/study notes:** Global reply port state is process-global in this variant; comments note cthreads may provide alternate behavior.

## `sources/base-system/glibc/mach/mig_memcpy.c`
- **Purpose:** Dedicated memcpy wrapper for MiG stubs/libraries.
- **Key symbols/config:** `__mig_memcpy(void*, const void*, vm_size_t)`.
- **Dependencies/integration:** Provides symbol used by generated stubs in `libmachuser`/`libhurduser`.
- **Risks/study notes:** Straight wrapper; mainly ABI/linkage glue.

## `sources/base-system/glibc/mach/mig_strlen.c`
- **Purpose:** Dedicated strlen wrapper for MiG stubs/libraries.
- **Key symbols/config:** `__mig_strlen(const char*) -> vm_size_t`.
- **Dependencies/integration:** Referenced by generated MiG code.
- **Risks/study notes:** Type conversion from `size_t` to `vm_size_t` is implicit.

## `sources/base-system/glibc/mach/mig_strncpy.c`
- **Purpose:** MiG-required bounded copy helper with return length.
- **Key symbols/config:** `__mig_strncpy`, uses `__stpncpy`, guarantees NUL when truncated buffer is full; weak alias `mig_strncpy`.
- **Dependencies/integration:** Called from MiG-generated code paths.
- **Risks/study notes:** Behavior differs from standard `strncpy` expectations; return is copied length excluding forced terminator.

## `sources/base-system/glibc/mach/msg-destroy.c`
- **Purpose:** Releases rights and VM memory contained in Mach messages.
- **Key symbols/config:** `__mach_msg_destroy`, helpers `mach_msg_destroy_port`/`mach_msg_destroy_memory`, complex descriptor iteration/alignment.
- **Dependencies/integration:** Used in server/reply failure paths (`msgserver.c`) and exported as `mach_msg_destroy`.
- **Risks/study notes:** Descriptor parsing is delicate; wrong size/alignment logic can leak or over-deallocate rights/memory.

## `sources/base-system/glibc/mach/msg.c`
- **Purpose:** Robust wrappers for Mach message send/receive traps with retry-on-interrupt semantics.
- **Key symbols/config:** `__mach_msg`, optional `__mach_msg_overwrite`, `__mach_msg_send`, `__mach_msg_receive`, weak aliases.
- **Dependencies/integration:** Core messaging primitive used by MiG stubs and msg server loop.
- **Risks/study notes:** Retry behavior depends on option bits (`MACH_SEND_INTERRUPT`, `MACH_RCV_INTERRUPT`); misuse can change interruption semantics.

## `sources/base-system/glibc/mach/msgserver.c`
- **Purpose:** Generic request/reply server loop around `mach_msg`.
- **Key symbols/config:** `__mach_msg_server_timeout`, `__mach_msg_server`, stack-allocated request/reply buffers, handling of `MIG_NO_REPLY` and large messages.
- **Dependencies/integration:** Uses demux callback contract expected by MiG servers; invokes `__mach_msg_destroy` on cleanup paths.
- **Risks/study notes:** Uses `alloca` and recursive retry for `MACH_RCV_TOO_LARGE`; potential deep stack use on adversarial message sizes.

## `sources/base-system/glibc/mach/mutex-init.c`
- **Purpose:** Initializes mutex memory to low-level lock initializer.
- **Key symbols/config:** `__mutex_init`, `libc_hidden_def`.
- **Dependencies/integration:** Works with `lock-intern.h` mutex abstraction.
- **Risks/study notes:** Assumes lock object starts with compatible integer field.

## `sources/base-system/glibc/mach/setup-thread.c`
- **Purpose:** Creates stack/TLS and seeds machine thread state for a Mach thread.
- **Key symbols/config:** `mach_setup_thread_impl`, `__mach_setup_thread`, `__mach_setup_thread_call`, `__mach_setup_tls`, red-zone via `__vm_protect`.
- **Dependencies/integration:** Depends on machine-specific macros from `thread_state.h`; TLS path uses `_dl_allocate_tls` + `_hurd_tls_new`.
- **Risks/study notes:** Architecture macros must be correct (`STACK_GROWTH_*`, `MACHINE_THREAD_STATE_*`); failed allocations/protect/state updates propagate `kern_return_t`.

## `sources/base-system/glibc/mach/setup-thread.h`
- **Purpose:** Declares call-oriented thread setup helper.
- **Key symbols/config:** `__mach_setup_thread_call(...)`.
- **Dependencies/integration:** Included where function-call ABI-compliant thread bootstrap is needed.
- **Risks/study notes:** Thin API surface; real complexity is machine-dependent implementation.

## `sources/base-system/glibc/mach/shortcut.awk`
- **Purpose:** Post-processes MiG-generated `_rpc` stubs into shortcut wrappers that prefer syscall fast path.
- **Key symbols/config:** Inputs via `-v alias/call/rpc/syscall`; rewrites function body to call syscall then fallback on `MACH_SEND_INTERRUPTED`; emits `weak_alias`/`libc_hidden_def`.
- **Dependencies/integration:** Used by `mach/Makefile` to generate `mach-shortcuts` routines.
- **Risks/study notes:** Parsing relies on exact MiG output shape; fragile to formatter/generator changes.

## `sources/base-system/glibc/mach/spin-lock.c`
- **Purpose:** Materializes out-of-line definitions for inline lock APIs and exports aliases.
- **Key symbols/config:** Forces inclusion with `__USE_EXTERN_INLINES`; emits aliases like `spin_lock`, `spin_unlock`, plus hidden defs.
- **Dependencies/integration:** Bridges header inlines to linkable symbols for ABI.
- **Risks/study notes:** Build config macro interplay (`_EXTERN_INLINE`) must match expectations or duplicate/missing definitions can occur.

## `sources/base-system/glibc/mach/spin-lock.h`
- **Purpose:** User-visible spin lock API naming layer over internals.
- **Key symbols/config:** `spin_lock_t`, `SPIN_LOCK_INITIALIZER`, macro aliases to `__spin_*`.
- **Dependencies/integration:** Includes `lock-intern.h` for actual implementation.
- **Risks/study notes:** Macro API implies no symbol indirection for most calls unless out-of-line versions are linked.

## `sources/base-system/glibc/mach/spin-solid.c`
- **Purpose:** “Solid” spin lock that yields CPU while contended.
- **Key symbols/config:** `__spin_lock_solid` loop using `__spin_lock_locked`, `__spin_try_lock`, and `__swtch_pri(0)`.
- **Dependencies/integration:** Uses Mach scheduler trap header `<mach/mach_traps.h>`.
- **Risks/study notes:** Busy/yield loop fairness and latency depend on scheduler behavior.

## `sources/base-system/glibc/mach/stack_chk_fail_local.c`
- **Purpose:** Reuses generic stack protector local-fail implementation for this subdir.
- **Key symbols/config:** Single include of `<debug/stack_chk_fail_local.c>`.
- **Dependencies/integration:** Ensures `libmachuser` can link stack-check fail local helper.
- **Risks/study notes:** Entire behavior delegated to shared debug implementation.

## `sources/base-system/glibc/mach/syscalls.awk`
- **Purpose:** Converts preprocessed syscall descriptor lines into make variables.
- **Key symbols/config:** Emits `sysno-<name>`, `nargs-<name>`, and final `mach-syscalls := ...`.
- **Dependencies/integration:** Consumed by `mach/Makefile` target generating `mach-syscalls.mk`.
- **Risks/study notes:** Assumes each input line is exactly `<name> <sysno> <argc>`; format drift breaks generated build metadata.

