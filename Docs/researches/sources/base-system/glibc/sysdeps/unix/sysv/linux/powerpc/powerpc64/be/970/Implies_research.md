# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/970/Implies

Source group: `group-003156-4b29a966372f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/powerpc64/be/970/Implies`

- **Purpose:** Declares additional sysdeps directories that this platform directory implicitly includes during glibc sysdeps resolution.
- **Declared entries:**  
  `powerpc/powerpc64/be/970/fpu`  
  `powerpc/powerpc64/be/970`
- **Important symbols/configuration:** No code symbols or macros are defined here; this is pure build-configuration metadata via sysdeps layering.
- **Dependencies:** Depends on the existence and correctness of the referenced sysdeps directories and their implementations (especially FPU-specific and base 970-specific overrides).
- **Integration role:** Influences file selection/precedence when configuring glibc for this target (PowerPC64 big-endian 970 on Linux SysV path). It ensures both generic 970 and 970 FPU-specific logic are pulled into the effective sysdeps set.
- **Risks:** Incorrect ordering or stale paths in `Implies` can silently select wrong implementations, causing ABI/runtime behavior issues that are hard to detect early.
- **Study notes:** Treat `Implies` as part of architecture feature composition. To understand actual behavior, follow into the two referenced directories and inspect which symbols/functions they override relative to higher-level PowerPC sysdeps.

