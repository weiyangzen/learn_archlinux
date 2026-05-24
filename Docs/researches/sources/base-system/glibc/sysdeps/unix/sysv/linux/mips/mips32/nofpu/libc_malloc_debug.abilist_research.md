# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/nofpu/libc_malloc_debug.abilist

Source group: `group-003120-8444b28629b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/nofpu/libc.abilist`

- **Purpose**: ABI contract file for the MIPS32 Linux **`nofpu`** glibc `libc` variant. It lists exported symbols and their symbol versions, so glibc can enforce backward-compatible dynamic linking.
- **Format / key configuration**: Each line is `VERSION SYMBOL KIND [SIZE]`.
  - `F` = function symbol.
  - `D` = data symbol, with hex size (for example `0x4`, `0x50`, `0xa0`).
  - Version namespaces include `GCC_3.0` (unwind/frame helpers) and many `GLIBC_*` generations from `2.0` through `2.43`.
- **Important symbol patterns**:
  - Core libc/POSIX surface (`open`, `read`, `pthread_*`, `clock_*`, `stat*`, `getaddrinfo`, stdio `_IO_*`, etc.).
  - Internal/compat symbols (`__libc_start_main`, `__xstat*`, `__fxstat*`, `_IO_*`, `__pthread_*`), which are ABI-visible even if not public API.
  - Major ABI-era transitions are visible: large `GLIBC_2.34` additions (post-libpthread/libdl merge behavior), `*time64` families, `GLIBC_2.38` C23 conversion entry points, `GLIBC_2.39` `stdc_*` bit utilities, `GLIBC_2.43` new allocation/memory-entry symbols.
- **Dependencies / coupling**: Tied to glibc symbol-version scripts, linker version maps, sysdeps for `unix/sysv/linux/mips/mips32/nofpu`, and ABI test/update tooling that diffs exported symbol sets.
- **Integration role**: Acts as a **golden allowlist** for what this architecture-specific `libc.so` may export. Build/test pipelines use it to detect accidental ABI drift.
- **Risks**:
  - Removing/renaming/changing versions of existing symbols breaks old binaries.
  - Changing data-symbol sizes or visibility can break runtime compatibility.
  - Internal-symbol exposure means refactors must preserve legacy entry points, increasing maintenance burden.
  - Architecture variant skew (`nofpu` vs other MIPS variants) can silently diverge if lists are not updated consistently.
- **Study notes**:
  - Treat this file as compatibility metadata, not implementation logic.
  - When auditing changes, focus on: version bumps, moved symbols between versions, new data symbols, and duplicated symbol names across version namespaces.
  - Pay special attention to entries added in recent versions (`2.38+`) because they often track standards and kernel interface evolution.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/mips32/nofpu/libc_malloc_debug.abilist`

- **Purpose**: ABI list for the malloc-debug export surface (debug allocator compatibility layer) for MIPS32 `nofpu`.
- **Important symbols**:
  - Classic allocation APIs: `malloc`, `calloc`, `realloc`, `free`, `memalign`, `valloc`, `pvalloc`, `posix_memalign`, `aligned_alloc`.
  - Debug/introspection APIs: `mcheck`, `mprobe`, `mtrace`, `muntrace`, `malloc_info`, `mallinfo`, `mallinfo2`, `malloc_get_state`, `malloc_set_state`.
  - Legacy hooks exposed as data symbols: `__malloc_hook`, `__free_hook`, `__realloc_hook`, `__memalign_hook`.
  - Newer sized-free ABI points in `GLIBC_2.43`: `free_sized`, `free_aligned_sized`.
- **Dependencies / coupling**: Couples to glibc malloc internals/compat layer and symbol versioning rules; consumed by dynamic-link ABI checks just like `libc.abilist`.
- **Integration role**: Defines the stable boundary for malloc-debug related symbols so tooling and older binaries relying on these entry points continue to resolve correctly.
- **Risks**:
  - Hook symbols are legacy-sensitive; dropping them can break old tooling/preload workflows.
  - `mallinfo`/`mallinfo2` coexistence can create semantic confusion across consumers.
  - Allocation ABI changes are high impact because they affect nearly all processes.
- **Study notes**:
  - This is a focused subset compared to full `libc.abilist`; use it to isolate allocator-compat concerns.
  - Version progression (`2.0` → `2.43`) shows how glibc keeps old allocator interfaces while adding newer observability and sized-deallocation entry points.

