# Research: sources/desktop/qtbase/examples/corelib/ipc/CMakeLists.txt

Source group: `group-013435-ae7e5382c2dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/ipc/CMakeLists.txt`

### Purpose
Build-gates the Corelib IPC examples in the CMake flow, only enabling examples when required Qt modules/features are available.

### Important symbols / configuration
- `if(NOT TARGET Qt6::Widgets) return()`  
  Hard early-exit: no examples unless `Qt6::Widgets` target exists.
- `QT_FEATURE_sharedmemory` + `QT_FEATURE_systemsemaphore`  
  Required together to add `sharedmemory` example.
- `QT_FEATURE_localserver` + `TARGET Qt6::Network`  
  Required to add `localfortuneserver` and `localfortuneclient`.
- `qt_internal_add_example(...)`  
  Qt-internal helper registering example subdirectories/targets.

### Dependencies
- Module targets: `Qt6::Widgets`, `Qt6::Network`.
- Feature flags: `sharedmemory`, `systemsemaphore`, `localserver`.

### Integration role
Acts as the CMake-side selector for which IPC example subprojects participate in the overall Qt examples build.

### Risks / edge cases
- Top-level `Widgets` requirement may skip otherwise non-Widgets-capable IPC examples.
- Feature mismatch across platforms can silently reduce built examples.
- Uses internal Qt CMake API (`qt_internal_add_example`), so behavior is tied to Qt’s own build infrastructure.

### Study notes
Compare with `ipc.pro` to understand parity between CMake and qmake gating logic during migration/maintenance.

---

## FILE: `sources/desktop/qtbase/examples/corelib/ipc/README`

### Purpose
High-level pointer: declares these are IPC examples and directs readers to official Qt example docs.

### Important symbols / configuration
- No build symbols; documentation-only file.

### Dependencies
- Implicit dependency on main Qt documentation site and its Examples index.

### Integration role
Serves as minimal onboarding text for humans browsing source tree.

### Risks / edge cases
- Very sparse; does not describe per-example prerequisites or platform caveats.

### Study notes
Use this as an index hint only; real behavioral/build details are in build scripts and per-example directories.

---

## FILE: `sources/desktop/qtbase/examples/corelib/ipc/ipc.pro`

### Purpose
qmake equivalent of the CMake file: defines IPC example subdirs conditionally.

### Important symbols / configuration
- `requires(qtHaveModule(widgets))`  
  Global requirement matching CMake’s Widgets gate.
- `TEMPLATE = subdirs`  
  This project aggregates child example projects.
- `qtConfig(sharedmemory): SUBDIRS = sharedmemory`
- `qtHaveModule(network) { QT_FOR_CONFIG += network; qtConfig(localserver): SUBDIRS += localfortuneserver localfortuneclient }`

### Dependencies
- Required module: `widgets`.
- Optional module: `network`.
- Optional features: `sharedmemory`, `localserver`.

### Integration role
Controls inclusion of IPC example subprojects in legacy/parallel qmake builds.

### Risks / edge cases
- Potential divergence risk with CMake logic if one side changes and the other is not updated.
- Network module availability is checked before `localserver`; missing module prevents local fortune examples regardless of feature flag.

### Study notes
Useful for tracing historical build behavior and validating CMake/qmake feature-gating consistency.

