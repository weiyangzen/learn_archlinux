# Chunk Research Report

## Scope
- Worker slot: `20`
- Chunk id: `chunk-4ce179abf890-00003-of-00006`
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.23`
- Byte range: `524288-786432`
- Content type: glibc ChangeLog metadata (commit log + file/function touch summaries)

## Boundary And Integrity Notes
- Chunk starts **mid-entry** (first line is a trailing file-touch bullet):
  - `s/unix/sysv/linux/mips/mips32/libdl.abilist: Modified.`
- First complete dated header visible:
  - `2021-06-03  Florian Weimer  <fweimer@redhat.com>`
- Chunk ends **mid-entry**:
  - trailing text: `2021-05-06  Florian Weimer  <fweimer@redhat.com>` then `COM`
- Parsed in this byte range:
  - ~`5439` lines
  - `165` visible `COMMIT:` IDs
  - time span from `2021-06-03` down to `2021-05-06`

## High-Level Themes In This Chunk
1. `dlfcn` consolidation into `libc` (`dlvsym`, `dlinfo`, `dladdr1`, `dlmopen`, `dlsym`, `dladdr`, `dlclose`, `dlerror`).
2. Large-scale `nptl` symbol migration into `libc` (pthread and C11 thread entrypoints, attrs, join/detach/cancel families).
3. ABI/version-map synchronization across almost all Linux architectures (`libc.abilist`, `libdl.abilist`, `libpthread.abilist`).
4. Runtime-loader and TLS initialization refactors (`_rtld_global_ro`, `_dl_*`, `__tls_pre_init_tp`, stack-permission path changes).
5. Test/support and correctness fixes around stack alignment, clock/time behavior, fd/name helpers, and leak/race cleanup.

## Visible APIs / Config / Data

### Public or externally observable API-symbol movement
The chunk repeatedly logs remove+reintroduce patterns using versioning macros, indicating symbol relocation while preserving ABI compatibility.

- `dlfcn`-related functions moved into `libc`:
  - `dlvsym`, `dlinfo`, `dladdr1`, `dlmopen`, `dlsym`, `dladdr`, `dlclose`, `dlerror`
  - internal implementation scaffolding appears: `*_args`, `*_doit`, `*_implementation`, `__*`, `___*`
- `nptl`/threading APIs moved into `libc`:
  - `pthread_create`, `thrd_create`
  - `pthread_sigqueue`, `pthread_setschedprio`, `pthread_setname_np`, `pthread_getname_np`
  - `pthread_getcpuclockid`
  - `pthread_getconcurrency`, `pthread_setconcurrency`
  - cancel helpers: `pthread_cancel`, `__pthread_register_cancel*`, `__pthread_unregister_cancel*`
  - attr APIs: `pthread_attr_set*`, `pthread_attr_get*`, `pthread_getattr_default_np`, `pthread_setattr_default_np`
  - join/detach APIs: `pthread_join` family, `pthread_detach`, `thrd_join`, `thrd_detach`
  - barrier attr APIs: `pthread_barrierattr_setpshared`, `pthread_barrierattr_getpshared`, `pthread_barrierattr_init`

### ABI/versioning and compatibility mechanisms explicitly touched
- Frequent use of:
  - `versioned_symbol`
  - `compat_symbol`
  - `OTHER_SHLIB_COMPAT (...)`
  - `strong_alias` / `weak_alias`
- Broad `Versions` and `*.abilist` churn across `libc`, `libdl`, `libpthread` indicates ABI re-indexing after library-content migration.
- `scripts/versions.awk` updates include:
  - add `local: *` to version nodes
  - add first-version strings/hashes metadata generation

### Config/build and platform data signals
- `configure` change removes `--enable-stackguard-randomization`.
- AArch64 feature/config updates include `HAVE_AARCH64_SVE_ASM`, BTI macro behavior (`BTI_C`, `BTI_J`), and A64FX optimized string routines.
- x86/powerpc/s390 HWCAP validation hooks are introduced or tightened.
- Warnings/annotations updates include GCC 11 mismatched dealloc attributes and additional attribute-access annotations.

### Data structure/state variable movement (internal but behavior-relevant)
- TLS/static-size globals migrated from scattered variables to centralized loader state (`_rtld_global_ro` related work).
- Stack-management globals and bookkeeping moved/centralized (in-flight stack, cache sizing, reclaim path updates).
- `__default_pthread_attr` and lock state exported as internal libc data symbols.

## Control-Flow / Behavioral Signals (Inferred)
Because this is ChangeLog text, control-flow statements are inferred from named function additions/removals and commit topics.

1. DSO boundary simplification:
- Behavior shifts from `libpthread`/`libdl` frontends to `libc`-resident implementations with compatibility aliases.
- Expected effect: fewer cross-DSO internal calls and reduced duplication between shared/static paths.

2. Loader/TLS init path sequencing refactor:
- Entries around `_dl_static_init` removal, `__rtld_static_init` edits, and `__tls_pre_init_tp` addition imply reordering of early TLS and loader state setup.
- Expected effect: safer startup and static-dlopen interactions.

3. Thread lifecycle/cancellation path cleanup:
- Multiple commits touch cancel registration/unregistration, join/detach and signal-init timing during `pthread_create`.
- Expected effect: reduced race windows and more deterministic thread state transitions.

4. Stack permission ownership change:
- Changing stack executable-permission handling from NPTL-centric code into loader-managed flow (`ld.so`) suggests a single authority for stack-perm transitions.

## Dependencies And Coupling
- Dominant touched subtree: `sysdeps` (`2536` file-touch lines), then `nptl` (`192`), `elf`, `dlfcn`.
- Key coupling surfaces:
  - `nptl/*` <-> `elf/*` (TLS, startup, loader locks, stack management)
  - `dlfcn/*` <-> `elf/*` (symbol resolution paths, versioning, dlerror handling)
  - `include/*` + `Versions` + `*.abilist` must move in lockstep
  - architecture-specific sysdeps must remain aligned with generic symbol-move strategy
- Recurrent dependency file: `shlib-compat.h`, signaling compatibility glue as a central mechanism.

## Risks In This Chunk
1. ABI regression risk:
- Massive synchronized edits across `libc/libdl/libpthread` abilists and `Versions` are error-prone, especially for lesser-used architectures.

2. Runtime symbol-resolution risk:
- Moving entrypoints into `libc` while retaining compatibility aliases can produce subtle symbol interposition or version-node mismatches.

3. Startup/loader race risk:
- TLS and rtld initialization reordering (`__tls_pre_init_tp`, static init cleanup) affects early process state and may fail only in specific static+dynamic edge cases.

4. Thread lifecycle regression risk:
- Refactoring cancel/join/detach/stack-reclaim logic can introduce latent races, deadlocks, or cleanup-order bugs.

5. Cross-arch divergence risk:
- HWCAP/ifunc and architecture-specific string/memory optimizations (x86, powerpc, aarch64, s390) may behave inconsistently if guard conditions drift.

## Unresolved Cross-Chunk References
- Start-of-chunk truncation indicates dependency on previous chunk (`00002`) for full context of the opening ABI-list block.
- End-of-chunk truncation (`COM` after `2021-05-06`) indicates next chunk (`00004`) contains the continuation.
- The broad `move into libc` campaign is clearly multi-commit and cross-chunk; complete before/after API mapping requires adjacent chunks to confirm final settled symbol placement.
- Loader/TLS refactors (`_dl_static_init` removal and related hooks) likely rely on earlier/later supporting commits not fully visible in this slice.

## Representative Commit Subjects Observed
- `dlfcn: Move dlvsym into libc`
- `dlfcn: Move dlinfo into libc`
- `dlfcn: Move dlmopen into libc`
- `dlfcn: Move dlerror into libc`
- `nptl: Move pthread_create, thrd_create into libc`
- `nptl: Move pthread_cancel into libc`
- `nptl: Move thread join functions into libc`
- `nptl: Move __free_tcb into libc`
- `nptl: Move changing of stack permissions into ld.so`
- `elf: Introduce __tls_pre_init_tp`

## Practical Takeaway
This chunk is primarily a deep ABI-preserving library-internal consolidation phase: `libdl`/`libpthread` entrypoints are progressively rehomed into `libc`, while rtld/TLS/thread internals are reshaped to support that consolidation. The highest operational risk area is ABI/version-map correctness across architectures and startup-threading edge cases.
