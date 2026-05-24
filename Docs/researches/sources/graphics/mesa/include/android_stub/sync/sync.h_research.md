# Research: sources/graphics/mesa/include/android_stub/sync/sync.h

Source group: `group-020655-24a2de52b18f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/android_stub/sync/sync.h`

### Purpose
- Provides a legacy Android sync header shim while code migrates to `ndk/sync.h`.
- Preserves include-path compatibility (`<android/sync.h>`, historically `sync/sync.h`) and transitional ABI/API usage.
- Exposes one legacy function declaration: `sync_wait(int fd, int timeout)` (timeout in milliseconds).

### Important Symbols / Configuration
- Include guard: `__SYS_CORE_SYNC_H`.
- C linkage wrappers: `__BEGIN_DECLS` / `__END_DECLS`.
- Transitional include: `#include "../ndk/sync.h"`.
- Legacy API surface still present here:
  - `int sync_wait(int fd, int timeout);`

### Dependencies
- Directly depends on sibling header `../ndk/sync.h` for newer sync interface declarations.
- Relies on macros (`__BEGIN_DECLS`, `__END_DECLS`) being defined via included headers/toolchain environment.

### Integration Role
- Acts as a compatibility bridge in Mesa’s Android stub include tree.
- Lets old and new clients compile during rename/migration from `sync/sync.h` to `android/sync.h`.
- Intended end state (per comments): this file becomes a thin include and eventually effectively replaced by `ndk/sync.h`.

### Risks / Maintenance Concerns
- Dual-interface phase can encourage accidental use of legacy APIs instead of NDK-only APIs.
- Relative include path (`../ndk/sync.h`) is layout-sensitive; tree moves could break it.
- Symlink/rename transition noted in comments implies potential downstream integration breakage if consumers lag updates.
- `sync_wait` declaration remains here; mismatch risk if implementation or newer headers evolve differently.

### Study Notes
- Treat this as migration scaffolding, not primary API definition.
- For current behavior, cross-read `ndk/sync.h` and find where `sync_wait` is implemented/used.
- Useful follow-up checks:
  - Count call sites still depending on `sync_wait`.
  - Verify whether any code includes old `sync/sync.h` path and still relies on symlink behavior.

