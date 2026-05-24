# Research: sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-2-0-35-1_python.expected32

Source group: `group-016652-1a7288c06cb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-0.expected`
- **Purpose:** Golden C++ output for `rcc` when packaging a single empty file (`data-0.txt`).
- **Important symbols/config:** `qt_resource_data` starts with `0x0,0x0,0x0,0x0` (length prefix = 0); `qt_resource_name`; `qt_resource_struct`; `qInitResources`/`qCleanupResources`; `QT_RCC_MANGLE_NAMESPACE`.
- **Dependencies:** Qt resource runtime APIs `qRegisterResourceData` / `qUnregisterResourceData`; compiler-specific pragmas.
- **Integration role:** Baseline assertion for zero-length payload encoding and auto-registration boilerplate.
- **Risks:** Timestamp and absolute-path variance are handled via `TIMESTAMP:` and `IGNORE:` markers; structural format changes in newer `rcc` versions will break this golden file.
- **Study notes:** Useful reference for minimum non-empty resource table shape (tree nodes still present even with empty data payload).

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-0.qrc`
- **Purpose:** Input manifest defining one resource file `data/data-0.txt`.
- **Important symbols/config:** `<RCC version="1.0">`, single `<qresource>` block.
- **Dependencies:** Consumed by `rcc`; relies on relative path resolution to `data/data-0.txt`.
- **Integration role:** Test fixture driving generation of `size-0.expected`.
- **Risks:** Any path/layout change in test data directory invalidates expected outputs.
- **Study notes:** Smallest `.qrc` case for this size-focused suite.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-1.expected`
- **Purpose:** Golden C++ output for one 1-byte file (`data-1.txt`).
- **Important symbols/config:** `qt_resource_data` contains 4-byte size header `...0x1` plus payload byte `0x40` (`'@'`).
- **Dependencies:** Same Qt runtime registration functions and namespace-mangling macros as other C++ expected files.
- **Integration role:** Verifies 1-byte resource encoding and related offset bookkeeping.
- **Risks:** Generator/version drift (header comments, ordering, metadata) can create false diffs.
- **Study notes:** Good contrast with `size-0.expected` to confirm exact size-prefix semantics.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-1.qrc`
- **Purpose:** Input manifest for `data/data-1.txt`.
- **Important symbols/config:** Same minimal RCC schema as `size-0.qrc`.
- **Dependencies:** `rcc` parser + file presence.
- **Integration role:** Fixture for 1-byte data path.
- **Risks:** Low; mostly path-coupling.
- **Study notes:** Isolates single-file case to avoid ordering confounders.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-2-0-35-1.expected`
- **Purpose:** Golden C++ output for a 4-file mixed-size bundle (2,0,35,1 bytes) in one ordering variant.
- **Important symbols/config:** `qt_resource_data` concatenates multiple `[length][payload]` entries; `qt_resource_struct` contains per-file offset/index metadata; `TIMESTAMP:` placeholders mark normalized mtime fields.
- **Dependencies:** Qt `rcc` codegen format (Qt 6.3.0 in header), Qt runtime resource registration.
- **Integration role:** Validates multi-resource packing, name table generation, and deterministic struct/data layout for one expected order.
- **Risks:** Order sensitivity across platforms/toolchains; absolute paths and timestamps require normalization.
- **Study notes:** Compare with `expected32` to understand architecture/version-dependent ordering differences while preserving logical resource set.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-2-0-35-1.expected32`
- **Purpose:** Alternate golden C++ output for same 4-file manifest but with different emitted ordering/offsets.
- **Important symbols/config:** Same symbols as `.expected`; reordered `qt_resource_data`, `qt_resource_name`, and struct offsets.
- **Dependencies:** Same runtime APIs; likely tied to a specific 32-bit or platform-specific deterministic order in test harness.
- **Integration role:** Prevents false failures when generator emits alternate-but-valid layout on another target class.
- **Risks:** If ordering behavior changes again, both expected files may need updates.
- **Study notes:** Confirms tests care about exact byte layout per target profile, not just resource semantic equivalence.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-2-0-35-1.qrc`
- **Purpose:** Input manifest listing four files in declared order: `2`, `0`, `35`, `1`.
- **Important symbols/config:** Single `<qresource>` with four `<file>` entries.
- **Dependencies:** All listed files must exist under `data/`.
- **Integration role:** Primary multi-size fixture; drives both standard and `expected32` outputs.
- **Risks:** File order in `.qrc` may not equal emitted order depending on generator internals, which is exactly what paired expected files capture.
- **Study notes:** Central fixture for studying offset math and packing order behavior.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-2-0-35-1_python.expected`
- **Purpose:** Golden Python (`PySide6`) resource module for the same 4-file fixture.
- **Important symbols/config:** `qt_resource_data/name/struct` as Python bytes literals; `qInitResources()` calling `QtCore.qRegisterResourceData(0x03, ...)`; immediate `qInitResources()` execution.
- **Dependencies:** `PySide6.QtCore` runtime; same `rcc` generation rules for binary blobs.
- **Integration role:** Validates Python backend parity with C++ backend for resource packing.
- **Risks:** Import-time side effects (auto registration) are intentional but can complicate isolated tests; timestamp placeholders still required.
- **Study notes:** Useful for understanding how C++ resource blobs map directly into Python byte strings.

### FILE: `sources/desktop/qtbase/tests/auto/tools/rcc/data/sizes/size-2-0-35-1_python.expected32`
- **Purpose:** Alternate Python golden output matching the alternate ordering profile (`expected32` equivalent).
- **Important symbols/config:** Same function/API shape as `python.expected`; reordered byte blobs and struct offsets.
- **Dependencies:** `PySide6` + target-specific `rcc` emission profile.
- **Integration role:** Ensures Python output tests remain robust across platform-dependent order variants.
- **Risks:** Divergence between C++ and Python variant mapping would indicate backend inconsistency.
- **Study notes:** Pairwise diff against `python.expected` is a direct way to inspect order/offset sensitivity without C++ macro noise.

