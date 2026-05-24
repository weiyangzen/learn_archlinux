# Research: sources/desktop/qtbase/mkspecs/integrity-armv7/qplatformdefs.h

Source group: `group-013806-37b6b164f41c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/integrity-armv7/qmake.conf`

**Purpose**
- Target-specific qmake spec fragment for Qt builds on **INTEGRITY armv7**.
- Extends a shared baseline rather than redefining toolchain/platform settings locally.

**Important symbols / configuration**
- `include(../common/ghs-integrity-armv7.conf)`
  - Pulls in the common Green Hills/INTEGRITY armv7 compiler, flags, and platform defaults.
- `DEFINES += QT_STATICPLUGIN`
  - Adds preprocessor define forcing/advertising static plugin usage at build time.

**Dependencies**
- Hard dependency on `../common/ghs-integrity-armv7.conf`.
- Implicit dependency on qmake spec resolution and whatever that included file sets (`QMAKE_*`, toolchain paths, ABI flags, etc.).

**Integration role**
- Acts as a thin override layer in the mkspec stack:
  - common INTEGRITY+GHS settings from shared file
  - this file adds one platform policy (`QT_STATICPLUGIN`) for this target variant.

**Risks / caveats**
- If the included common config changes, this target behavior changes transitively.
- `QT_STATICPLUGIN` can alter plugin discovery/link behavior; mismatches with runtime expectations (dynamic plugins) may cause missing-feature issues.

**Study notes**
- To fully understand behavior, inspect `ghs-integrity-armv7.conf` for compiler/linker/sysroot defaults.
- Verify where this mkspec is selected in build invocations (`-spec integrity-armv7` or equivalent).

---

### `sources/desktop/qtbase/mkspecs/integrity-armv7/qplatformdefs.h`

**Purpose**
- Platform abstraction header entry point for this mkspec.
- Delegates all actual platform macro/type definitions to a shared INTEGRITY header.

**Important symbols / configuration**
- Include guard: `QPLATFORMDEFS_H`.
- `#include "../common/integrity/qplatformdefs.h"`
  - Centralizes POSIX/platform compatibility definitions in common location.

**Dependencies**
- Direct dependency on `../common/integrity/qplatformdefs.h`.
- Indirect dependency on QtCore/qglobal platform assumptions that consume these defs.

**Integration role**
- Keeps the `integrity-armv7` spec minimal and consistent with other INTEGRITY targets.
- Ensures armv7 variant inherits the same low-level platform definitions as common INTEGRITY configuration.

**Risks / caveats**
- Any ABI/OS nuance specific to armv7 must be handled upstream in common header; this file itself cannot compensate.
- Incorrect or incomplete common header definitions propagate to all specs that include it.

**Study notes**
- Review common `integrity/qplatformdefs.h` for filesystem, I/O, socket, and libc macro mappings.
- Check whether any armv7-specific deviations exist elsewhere (since none are present here).

