# Research: sources/base-system/btrfs-progs/common/inject-error.h

- Purpose: Compile-time interface for error injection macro.
- Important symbols/config: `inject_error(cookie)` expands to runtime hook only when `INJECT` defined; otherwise constant false.
- Dependencies: `stdbool.h`.
- Integration role: Lets production code keep injection call sites with zero runtime cost in normal builds.
- Risks: Cookie namespace is ad hoc; collisions across modules can reduce test specificity.
- Study notes: File keeps API surface intentionally tiny to minimize coupling.
