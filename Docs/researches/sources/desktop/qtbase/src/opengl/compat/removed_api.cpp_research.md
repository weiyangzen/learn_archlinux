# Research: sources/desktop/qtbase/src/opengl/compat/removed_api.cpp

Source group: `group-014493-9727d1c5894b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/opengl/compat/removed_api.cpp`

### Purpose
Provides a dedicated compatibility implementation unit for OpenGL APIs removed from public headers across Qt versions. It is gated by versioned `QT_OPENGL_REMOVED_SINCE(...)` blocks so legacy symbols can be supplied conditionally.

### Important symbols / configuration
- `QT_OPENGL_BUILD_REMOVED_API`: build-time define enabling removed-API compilation path.
- `QT_OPENGL_REMOVED_SINCE(6, 8)` and `QT_OPENGL_REMOVED_SINCE(6, 9)`: version gates controlling which removed APIs are compiled.
- `QT_USE_NAMESPACE`: applies Qt namespace usage in this translation unit.

### Dependencies
- `qtopenglglobal.h`: OpenGL module global config/macros (including removed-API gating machinery).
- `qopenglfunctions_4_5_compatibility.h` and `qopenglfunctions_4_5_core.h`: currently included under the 6.8 removal gate; comments indicate inline API reliance.

### Integration role
Acts as a central placeholder/collector for out-of-line implementations of APIs removed from headers, organized by Qt removal version. Comments prescribe alphabetical section ordering to minimize merge conflicts when future removed APIs are added.

### Risks
- Currently mostly scaffold/comment structure; easy to miss adding required implementations when APIs are removed.
- Version-gate mistakes (`REMOVED_SINCE` boundaries) can cause symbol availability regressions or duplicate definitions.
- Including inline-heavy headers here may unintentionally change linkage/ODR behavior if future code is added carelessly.

### Study notes
- Treat this file as part of Qt’s source-compatibility strategy, not runtime feature logic.
- When tracking API removals, cross-check corresponding headers/changelogs for required out-of-line symbol stubs.
- Verify how `QT_OPENGL_REMOVED_SINCE` is defined in module globals to understand exact compile-time behavior.

