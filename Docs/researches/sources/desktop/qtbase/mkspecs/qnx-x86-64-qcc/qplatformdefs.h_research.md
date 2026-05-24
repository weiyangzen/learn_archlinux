# Research: sources/desktop/qtbase/mkspecs/qnx-x86-64-qcc/qplatformdefs.h

Source group: `group-013838-5f712ace3769`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/qnx-x86-64-qcc/qmake.conf`

### Purpose
Defines qmake build-spec behavior for Qt builds targeting QNX on x86-64 with the QCC toolchain.

### Important symbols / configuration
- `QMAKE_LFLAGS_SHLIB += -Wl,-z,relro -Wl,-z,now`
  - Appends linker hardening flags for shared libraries:
    - `relro`: read-only relocation protection.
    - `now`: immediate symbol binding (disables lazy binding).
- `include(../common/qcc-base-qnx-x86-64.conf)`
  - Pulls in the base spec for this platform/toolchain combination.

### Dependencies
- Directly depends on `../common/qcc-base-qnx-x86-64.conf` for the bulk of compiler/linker/platform defaults.
- Implicitly depends on QNX `qcc` + compatible linker honoring `-Wl,...` options.

### Integration role
- Acts as a thin override/extension layer: mostly inherits common settings, while enforcing stronger shared-library linker security defaults.
- Participates in Qt mkspec resolution when this target spec is selected.

### Risks / gotchas
- `-z,now` can slightly increase startup cost and may expose unresolved symbols at load time that lazy binding might defer.
- If the underlying linker behavior differs across QNX toolchain versions, hardening flags could be ignored or produce warnings/errors.

### Study notes
- To understand full behavior, inspect the included base conf first.
- Compare with sibling mkspecs (e.g., non-`x86-64` or non-`qcc`) to isolate what is platform-specific vs inherited.

---

## `sources/desktop/qtbase/mkspecs/qnx-x86-64-qcc/qplatformdefs.h`

### Purpose
Provides platform definition header wiring for QNX x86-64 qcc mkspec by reusing existing definitions from a related QNX x86 spec.

### Important symbols / configuration
- Single include:
  - `#include "../qnx-x86-qcc/qplatformdefs.h"`

### Dependencies
- Fully dependent on `../qnx-x86-qcc/qplatformdefs.h` for actual macro/type/platform definitions.
- No local symbol definitions in this file.

### Integration role
- Serves as an indirection/alias layer, allowing x86-64 spec to share platform defs with x86 QNX qcc spec.
- Reduces duplication across closely related targets.

### Risks / gotchas
- Assumes x86 and x86-64 platform definitions are compatible for all needed ABI/platform macros.
- Future divergence between 32-bit and 64-bit needs could make this reuse fragile if not revisited.

### Study notes
- Real platform behavior is in the included x86 header; this file is effectively a compatibility bridge.
- If debugging architecture-specific issues, verify whether shared defs hide missing 64-bit-specific adjustments.

