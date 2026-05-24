# Research: sources/desktop/qtbase/mkspecs/wasm-emscripten-64/qplatformdefs.h

Source group: `group-013857-1dc327fcf8d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/wasm-emscripten-64/qmake.conf`

- **Purpose**
  - Defines a Qt `qmake` mkspec variant for **64-bit WebAssembly memory mode** with Emscripten.
  - Extends the shared wasm config instead of redefining the full toolchain setup.

- **Important symbols/configuration**
  - `include(../common/wasm/wasm.conf)`: inherits baseline wasm/Emscripten settings.
  - `QMAKE_CFLAGS += -s MEMORY64=1`
  - `QMAKE_CXXFLAGS += -s MEMORY64=1`
  - `QMAKE_LFLAGS += -s MEMORY64=1`
  - The same `MEMORY64` flag is applied consistently to C, C++, and linker stages.

- **Dependencies**
  - Direct dependency on `../common/wasm/wasm.conf`.
  - Implicit dependency on Emscripten supporting the `-s MEMORY64=1` setting and downstream tool/browser compatibility.

- **Integration role**
  - Serves as a thin specialization layer for Qt builds targeting wasm64, likely selected via mkspec name (`wasm-emscripten-64`).
  - Keeps common behavior centralized in shared wasm spec while adding only the 64-bit memory toggle.

- **Risks / caveats**
  - Build/runtime incompatibility if any stage omits `MEMORY64` (this file mitigates that by setting all three flag buckets).
  - Potential ecosystem mismatch: some libs/tools/runtime environments may still assume wasm32.
  - Behavioral/perf differences from wasm32 may appear in pointer-size-sensitive code.

- **Study notes**
  - Compare against `wasm-emscripten` (non-64) spec to isolate exact deltas.
  - Verify how Qt CI gates wasm64 support and which browser/runtime versions are expected.

---

### `sources/desktop/qtbase/mkspecs/wasm-emscripten-64/qplatformdefs.h`

- **Purpose**
  - Provides platform definitions header for this mkspec by forwarding to the shared wasm platform defs.

- **Important symbols/configuration**
  - Include guard: `QPLATFORMDEFS_H`.
  - Single include: `#include "../common/wasm/qplatformdefs.h"`.

- **Dependencies**
  - Fully depends on `../common/wasm/qplatformdefs.h` for actual platform macro/type/function mappings.

- **Integration role**
  - Ensures the wasm64 mkspec reuses the same platform definition layer as common wasm, avoiding duplication.
  - Indicates that wasm64 differences are handled in build flags/config (e.g., `qmake.conf`), not in platform defs here.

- **Risks / caveats**
  - If wasm64 ever needs distinct low-level platform defs, this passthrough header could hide required divergence.
  - Changes in common wasm defs directly affect this target.

- **Study notes**
  - Inspect common wasm `qplatformdefs.h` to confirm assumptions about pointer/ABI-sensitive macros under MEMORY64.
  - Track whether Qt introduces a dedicated wasm64 platform-defs split in future revisions.

