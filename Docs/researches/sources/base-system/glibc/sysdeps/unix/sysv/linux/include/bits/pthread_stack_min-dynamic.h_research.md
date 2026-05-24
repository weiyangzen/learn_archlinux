# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/include/bits/pthread_stack_min-dynamic.h

Source group: `group-003097-44cef51d685c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/bits/mman-shared.h`
- **Purpose:** Internal wrapper for Linux `mman` shared definitions, plus glibc-internal protected-memory-key symbol declarations.
- **Important symbols/config:** Declares internal aliases `__pkey_alloc`, `__pkey_free`, `__pkey_mprotect`, `__pkey_get`, `__pkey_set` via `extern __typeof(...)`, then marks them with `libc_hidden_proto(...)`.
- **Build gating:** Extra declarations are only active when `_ISOMAC` is **not** defined (glibc internal build context).
- **Dependencies:** Pulls base shared definitions from `sysdeps/unix/sysv/linux/bits/mman-shared.h`; relies on visible prototypes for `pkey_*` names and glibc hidden-symbol macros.
- **Integration role:** Bridges public-ish API names to hidden internal entry points so libc internals can call protected variants without external symbol exposure costs.
- **Risks:** Prototype drift between `pkey_*` and `__pkey_*`, `_ISOMAC` misuse causing wrong header surface, and platform/kernel support gaps around pkeys.
- **Study notes:** Follow where `pkey_*` are first declared and where `libc_hidden_proto` resolves to confirm visibility/linkage behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/bits/pthread_stack_min-dynamic.h`
- **Purpose:** Controls how `PTHREAD_STACK_MIN`-related header content is selected between ISO-wrapper mode and glibc internal build mode.
- **Important symbols/config:** Uses `_ISOMAC` switch; comment explicitly says glibc build should not define `PTHREAD_STACK_MIN` as `__sysconf(_SC_THREAD_STACK_MIN)`.
- **Dependencies:** In `_ISOMAC` mode includes `sysdeps/unix/sysv/linux/bits/pthread_stack_min-dynamic.h`; otherwise includes `<bits/pthread_stack_min.h>`.
- **Integration role:** Prevents internal glibc builds from depending on runtime `sysconf` machinery for this constant-like value, while preserving external/header behavior path.
- **Risks:** Divergence between external and internal stack-min semantics, include-path confusion if similarly named headers differ across build/install trees.
- **Study notes:** Compare the two included target headers to map exactly when value is compile-time vs runtime-derived.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/include/bits/syscall.h`
- **Purpose:** Thin indirection header to the build-generated syscall-number definitions.
- **Important symbols/config:** No local constants/functions; just `#include <misc/bits/syscall.h>` with note that the “real” file is generated in `$(objdir)/misc/bits`.
- **Dependencies:** Requires build system generation step for `misc/bits/syscall.h`; include search paths must prioritize build output.
- **Integration role:** Keeps source tree stable while allowing target-specific/generated syscall definitions to be injected at build time.
- **Risks:** Missing/stale generated header breaks compilation or yields wrong syscall numbers; cross-build path misconfiguration can pick incorrect file.
- **Study notes:** Check generation rules for `misc/bits/syscall.h` and confirm per-arch syscall mapping provenance.

