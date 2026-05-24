# Research: sources/base-system/shadow/lib/shadow/grp/agetgroups.h

Source group: `group-004445-d0b3a775a9a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/lib/shadow/grp/agetgroups.c`

- **Purpose:** Translation unit that provides the out-of-line definition hook for `agetgroups()` via `extern inline`, so the inline implementation in the header can still have a linkable symbol when needed by compiler/linker mode.
- **Important symbols/configuration:**  
  `extern inline gid_t *agetgroups(size_t *ngids);` plus includes of `config.h` and `shadow/grp/agetgroups.h`.
- **Dependencies:** Relies entirely on declarations/inline body from [`agetgroups.h`], plus system type headers (`<stddef.h>`, `<sys/types.h>`).
- **Integration role:** Acts as ABI/link integration glue for the helper function; no business logic here.
- **Risks:** `extern inline` semantics vary by compiler/language mode (`gnu89` vs C99 inline behavior). Misconfigured build flags could cause duplicate/missing symbol issues.
- **Study notes:** Main behavior is not in this file; treat this as linkage scaffolding and inspect header for logic.

### `sources/base-system/shadow/lib/shadow/grp/agetgroups.h`

- **Purpose:** Defines `agetgroups()`, a heap-allocating wrapper around `getgroups(3)` that returns a dynamically allocated `gid_t[]` and writes element count to `*ngids`.
- **Important symbols/configuration:**  
  `ATTR_ACCESS(write_only, 1)`, `ATTR_MALLOC(free)`, `malloc_T`, inline `agetgroups(size_t *ngids)`. Uses `n = n ?: 1;` to force at least 1-slot allocation when no supplementary groups.
- **Dependencies:**  
  System: `getgroups()` (`<unistd.h>`), `gid_t` (`<sys/types.h>`), `free()` (`<stdlib.h>`).  
  Project: `alloc/malloc.h` (typed allocation macro), `attr.h` (compiler attributes), `config.h`.
- **Integration role:** Convenience/safety utility in Shadow’s group-handling library; centralizes common two-call `getgroups` pattern and ownership contract (caller must `free` returned pointer).
- **Risks:**  
  Returns `NULL` on multiple failure paths without preserving/annotating error context beyond `errno` side effects.  
  Potential race window between first and second `getgroups` calls if group list changes; second call may fail.  
  API assumes `ngids` is valid non-NULL; no defensive null check.
- **Study notes:**  
  Ownership model is explicit via attribute (`malloc(free)`), useful for static analysis.  
  `n ?: 1` idiom is GNU extension style; confirm toolchain expectations.  
  Behavior mirrors standard `getgroups` contract but hides buffer sizing boilerplate.

