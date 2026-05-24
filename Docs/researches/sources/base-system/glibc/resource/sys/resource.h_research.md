# Research: sources/base-system/glibc/resource/sys/resource.h

Source group: `group-002570-1a975c40c4c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/resource/sys/resource.h`

- **Purpose**
  - Public glibc header for POSIX/XSI resource-control APIs: resource limits, usage accounting, and process priority controls.
  - Provides ABI-stable function declarations while selecting type strictness and 32/64-bit variants via feature macros.

- **Important symbols and configuration**
  - Type gating:
    - `id_t` typedef guarded by `__id_t_defined`.
    - Internal argument typedefs switch by feature mode:
      - GNU C mode (`__USE_GNU` and not C++): enum-typed `__rlimit_resource_t`, `__rusage_who_t`, `__priority_which_t` for stronger compile-time checks.
      - Otherwise: plain `int` for X/Open compatibility.
  - API declarations:
    - Limits: `getrlimit`, `setrlimit`, optional `getrlimit64`, `setrlimit64`.
    - Usage: `getrusage` (optionally redirected to `__getrusage64` under `__USE_TIME64_REDIRECTS`).
    - Priority: `getpriority`, `setpriority`.
  - Large-file/time redirection logic:
    - `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__REDIRECT_NTH`.
    - `__USE_TIME64_REDIRECTS` for time64-safe `getrusage`.

- **Dependencies**
  - Includes `<features.h>` for feature-test macro policy.
  - Includes `<bits/resource.h>` for platform-specific enums/structs/constants (`struct rlimit`, `struct rusage`, limit/resource IDs).
  - Uses glibc declaration macros: `__BEGIN_DECLS`, `__END_DECLS`, `__THROW`, `__nonnull`.

- **Integration role**
  - Sits at libc API boundary: consumers include this header; actual syscall wrappers/implementations are elsewhere in glibc.
  - Ensures caller source sees correct symbol/prototype mapping for selected ABI mode (LFS/time64/gnu extensions).

- **Risks / edge concerns**
  - Feature-macro-sensitive behavior can change visible types and symbol bindings; mixed compile settings across TU boundaries can cause subtle issues.
  - Macro redirection (`#define getrlimit getrlimit64`) can affect debugging/symbol expectations.
  - `getpriority` returns `-1` both as valid value and error indicator in some Unix semantics; callers must check `errno` discipline (not documented here, but relevant operationally).

- **Study notes**
  - Track how `__USE_FILE_OFFSET64` and `__USE_TIME64_REDIRECTS` are set in this repo’s build flags.
  - Cross-read `bits/resource.h` for concrete enum values and struct layouts per architecture.
  - Verify C vs C++ compilation paths where enum-based type checking is intentionally disabled for C++.

## `sources/base-system/glibc/resource/sys/vlimit.h`

- **Purpose**
  - Legacy compatibility header for obsolete `vlimit` interface, explicitly marked superseded by `<sys/resource.h>`.

- **Important symbols and configuration**
  - `enum __vlimit_resource` with legacy limit kinds:
    - `LIM_NORAISE`, `LIM_CPU`, `LIM_FSIZE`, `LIM_DATA`, `LIM_STACK`, `LIM_CORE`, `LIM_MAXRSS`.
  - `#define INFINITY 0x7fffffff` for “no limit” in this API.
  - Function declaration: `int vlimit(enum __vlimit_resource, int)`.

- **Dependencies**
  - Includes `<features.h>` and uses `__BEGIN_DECLS` / `__END_DECLS`, `__THROW`.
  - No direct include of `<sys/resource.h>`; this is standalone legacy surface.

- **Integration role**
  - Compatibility shim for old BSD-style source code expecting `vlimit` symbols/constants.
  - Coexists with modern resource APIs but should not be primary interface for new code.

- **Risks / edge concerns**
  - Comments note partial/non-implementation history (`LIM_NORAISE` not implemented by recent BSD/glibc), so behavior may be absent or non-portable.
  - `INFINITY` macro name is generic and can collide with other headers/math contexts.
  - `int`-based value range and semantics are legacy; can mismatch modern 64-bit limit expectations.

- **Study notes**
  - Treat as historical/compat only; prefer auditing callsites toward `getrlimit`/`setrlimit`.
  - If this header is used, confirm runtime behavior of each `LIM_*` in target libc/kernel combination rather than assuming comment-era semantics.

