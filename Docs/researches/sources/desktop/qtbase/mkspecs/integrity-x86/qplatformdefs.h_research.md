# Research: sources/desktop/qtbase/mkspecs/integrity-x86/qplatformdefs.h

Source group: `group-013809-fadd05f8030f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/integrity-x86/qmake.conf`

**Purpose**
Defines qmake build-spec overrides for INTEGRITY x86 32-bit targets.

**Important symbols / configuration**
- `include(../common/ghs-integrity-x86.conf)`: imports the shared Green Hills/INTEGRITY x86 baseline settings.
- `QMAKE_CFLAGS += -cpu=Corei`: appends a target CPU tuning flag for compiler invocations.
- `DEFINES += QT_STATICPLUGIN`: adds a preprocessor define indicating static plugin usage.

**Dependencies**
- Relies directly on `../common/ghs-integrity-x86.conf` for most platform/toolchain defaults.
- Assumes compiler/toolchain accepts `-cpu=Corei` (likely Green Hills toolchain context from included file).

**Integration role**
- Acts as a thin specialization layer in the Qt mkspec hierarchy: it does not define a full toolchain config itself, but adjusts flags/macros on top of the common INTEGRITY x86 spec.

**Risks**
- CPU flag hardcoding (`Corei`) may be too specific for non-Core i-class x86 targets.
- `QT_STATICPLUGIN` globally affects compile-time behavior; mismatch with deployment/plugin model could cause runtime/packaging issues.
- Most behavior is indirect via the included common config; hidden changes there can alter this spec.

**Study notes**
- To fully understand effective build behavior, inspect `../common/ghs-integrity-x86.conf` next.
- Track where `QT_STATICPLUGIN` is consumed in QtBase/plugin loading paths to confirm expected linkage model.

---

### FILE: `sources/desktop/qtbase/mkspecs/integrity-x86/qplatformdefs.h`

**Purpose**
Provides platform-definition indirection for this mkspec by forwarding to shared INTEGRITY platform defs.

**Important symbols / configuration**
- Include guard: `QPLATFORMDEFS_H`.
- `#include "../common/integrity/qplatformdefs.h"`: delegates all platform-specific macro/type/OS definitions to a common header.

**Dependencies**
- Fully depends on `../common/integrity/qplatformdefs.h`; this file contains no local overrides.
- Includes Qt dual/triple licensing header and Green Hills copyright notice.

**Integration role**
- Serves as the mkspec-local `qplatformdefs.h` entry point expected by Qt build logic, while centralizing actual definitions in the common INTEGRITY header.

**Risks**
- Any ABI/OS macro changes in the common header propagate here without local control.
- Path-coupled include (`../common/integrity/...`) depends on stable mkspec directory layout.

**Study notes**
- For syscall/file/CRT macro behavior, inspect `../common/integrity/qplatformdefs.h` directly.
- Compare with other INTEGRITY mkspec `qplatformdefs.h` files to identify whether this target intentionally has zero deltas.

