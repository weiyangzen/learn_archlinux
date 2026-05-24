# Research: sources/base-system/shadow/lib/string/memset/memzero.c

Source group: `group-004453-ccb88124a104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/lib/string/memset/memzero.c`

### Purpose
Translation unit that provides external definitions for `inline` APIs declared in `memzero.h`, so linkers have concrete symbols when needed.

### Important symbols / configuration
- `extern inline void *memzero(void *ptr, size_t size);`
- `extern inline char *strzero(char *s);`
- Relies on `config.h` and the inline bodies from `string/memset/memzero.h`.

### Dependencies
- Internal header: `string/memset/memzero.h`
- Standard type header: `<stddef.h>`

### Integration role
- Works with the header’s inline implementations to balance performance (inlining) and symbol availability across compilation units/toolchains.

### Risks
- `extern inline` behavior is compiler-mode sensitive (GNU/C standard differences). Build flags and compiler semantics must match project expectations to avoid duplicate/missing symbols.

### Study notes
- This file is intentionally minimal; most behavior is in the header.
- When auditing call sites, treat this as linkage scaffolding, not logic.

---

## `sources/base-system/shadow/lib/string/memset/memzero.h`

### Purpose
Defines explicit memory/string zeroing helpers intended for security-sensitive wiping that should resist optimizer removal.

### Important symbols / configuration
- Macro: `memzero_a(arr)` -> `memzero(arr, sizeof_a(arr))` (array-size-safe wipe helper).
- API:
  - `void *memzero(void *ptr, size_t size)`
  - `char *strzero(char *s)`
- Feature-selection via `config.h` macros:
  - `HAVE_MEMSET_EXPLICIT` -> `memset_explicit`
  - `HAVE_EXPLICIT_BZERO` -> `explicit_bzero`
  - Fallback: `bzero` + empty `asm volatile` memory clobber barrier

### Dependencies
- Standard headers: `<stddef.h>`, `<string.h>`, `<strings.h>`
- Internal header: `"sizeof.h"` (for `sizeof_a`)
- Platform/config detection via `"config.h"`

### Integration role
- Provides a central abstraction for zeroization across libc/platform variants.
- Lets higher-level code call one API while build-time config picks the strongest available primitive.

### Risks
- Fallback (`bzero` + asm barrier) is less authoritative than dedicated explicit-zero libc APIs; portability and optimizer behavior must be validated per toolchain.
- `strzero(s)` uses `strlen(s)`, so it zeroes characters up to but not including the terminator byte (`'\0'`); this is usually fine but worth noting in strict wipe policies.
- `strzero` requires a valid NUL-terminated string; misuse on non-terminated buffers is unsafe.

### Study notes
- `memzero_a` is safer for fixed arrays than manual size passing.
- If auditing secret handling paths, prioritize whether builds hit `memset_explicit`/`explicit_bzero` vs fallback.

