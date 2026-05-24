# Research: sources/base-system/glibc/include/gnu/libc-version.h

Source group: `group-002335-dcef928a5e6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/include/gnu/libc-version.h`

### Purpose
Public GNU libc header exposing runtime libc identity APIs (release channel and version string) to C/C++ callers.

### Important symbols / configuration
- Include guard: `_GNU_LIBC_VERSION_H`.
- Includes `<features.h>` for libc portability macros.
- `__BEGIN_DECLS` / `__END_DECLS`: ensures C linkage in C++.
- Exported functions:
  - `const char *gnu_get_libc_release(void) __THROW;`
  - `const char *gnu_get_libc_version(void) __THROW;`
- `__THROW` marks non-throwing ABI contract in glibc headers.

### Dependencies
- Direct: `<features.h>` (macro definitions and decl wrappers).
- Runtime: glibc implementation of the two exported functions in libc.

### Integration role
- Acts as the stable interface for programs/tools that query the active glibc at runtime (diagnostics, compatibility checks, environment introspection).
- Header is small and ABI-facing: declaration quality/stability matters more than internal logic.

### Risks
- Consumers may misuse version/release strings for hard feature gating (string parsing is brittle).
- If included in non-glibc environments, availability may vary; code should guard portability.
- Pointer lifetime/thread-safety behavior is not described here; callers should treat returned strings as read-only and not free them.

### Study notes
- Track where these functions are defined and how returned strings are sourced.
- Compare with compile-time macros (e.g., glibc version macros) to understand runtime-vs-build-time checks.
- Good candidate for symbol-version / ABI map follow-up in glibc sources.

---

## FILE: `sources/base-system/glibc/include/gnu/stubs.h`

### Purpose
Build-time placeholder header used only during libc compilation in the source tree.

### Important symbols / configuration
- No declarations/macros in this placeholder.
- Comment states installed `gnu/stubs.h` is generated at `make install`.

### Dependencies
- None in this file body.
- Process dependency: glibc build/install system generates the real installed header.

### Integration role
- Prevents missing-include failures while building libc before generated headers are installed.
- Marks a split between in-tree bootstrap headers and final installed API surface.

### Risks
- Using this placeholder outside intended build context could hide missing ABI stub definitions.
- Tooling that scans headers may incorrectly assume `gnu/stubs.h` is empty unless it inspects installed/generated outputs.

### Study notes
- Follow generation path in build scripts/Makefiles to inspect real `stubs.h` content.
- Correlate generated stubs with architecture/config-specific symbol availability.

