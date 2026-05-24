# Research: sources/desktop/qtbase/tests/manual/qtabletevent/qtabletevent.pro

Source group: `group-017259-c68efe4fef2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/CMakeLists.txt`

### Purpose
Defines the CMake-side subproject layout for manual `qtabletevent` tests in `qtbase`.

### Important symbols / configuration
- `add_subdirectory(event_compression)`
- `add_subdirectory(regular_widgets)`
- Commented out:
  - `#add_subdirectory(device_information) # TODO: no member named 'staticQtMetaObject'`

### Dependencies
- Depends on each listed subdirectory being a valid CMake project with its own `CMakeLists.txt`.
- Implicitly tied to Qt’s CMake test/manual build flow.

### Integration role
- Controls which manual tablet-event test apps are built when using CMake.
- Current CMake integration excludes `device_information`, likely due to unresolved build/API issue (`staticQtMetaObject`-related).

### Risks
- Build-system divergence versus qmake config (qmake still includes `device_information`).
- Developers using CMake may miss coverage/functionality present in qmake builds.
- TODO may become stale if upstream issue is fixed but line remains commented.

### Study notes
- Verify whether `device_information` now compiles with current Qt/CMake toolchain.
- Track where the `staticQtMetaObject` error originates (likely QObject/metaobject usage mismatch or generated moc assumptions).
- Compare resulting manual test set between CMake and qmake pipelines.

---

## FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/qtabletevent.pro`

### Purpose
Defines the qmake-side subdirs project for manual `qtabletevent` tests.

### Important symbols / configuration
- `TEMPLATE=subdirs`
- `SUBDIRS = device_information \ event_compression \ regular_widgets`

### Dependencies
- Requires qmake and valid `.pro` projects in each listed subdirectory.
- Uses Qt’s legacy qmake project composition.

### Integration role
- Enables all three manual test subprojects under qmake, including `device_information`.
- Serves as legacy/parallel build-system definition alongside CMake.

### Risks
- Out-of-sync with CMake file: qmake includes `device_information`, CMake excludes it.
- Potential confusion in CI/local repro when switching build systems.
- If `device_information` is broken in modern Qt, qmake users may still hit failures.

### Study notes
- Treat this as evidence of transitional build-system parity gap.
- Check whether project policy intends full CMake migration or continued dual support.
- If parity is required, create/track a task to either fix CMake inclusion or align qmake exclusion temporarily.

