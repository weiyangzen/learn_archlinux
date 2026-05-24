# Research: sources/desktop/qtbase/tests/manual/rhi/CMakeLists.txt

Source group: `group-017277-d05f4a69f288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/rhi/CMakeLists.txt`

### Purpose
Top-level CMake aggregator for Qt `qtbase` manual RHI (Rendering Hardware Interface) test apps. It does not define targets itself; it includes many per-scenario subdirectories so each manual graphics test can be built.

### Important symbols / configuration
- Repeated `add_subdirectory(...)` entries enumerate individual manual test projects (texture formats, MSAA, cubemaps, compute, instancing, tessellation, multiview, VRS, etc.).
- Conditional gate:
  - `if(QT_FEATURE_widgets)` → includes `rhiwidgetproto` only when Qt Widgets feature is enabled.
- No custom variables, options, or compile flags are set here.

### Dependencies
- Build-time dependency on CMake and the existence of each listed child directory with its own `CMakeLists.txt`.
- Feature dependency on Qt configuration symbol `QT_FEATURE_widgets` for widget-based prototype coverage.
- Implicit dependency on Qt RHI-capable modules/tests infrastructure from parent `qtbase` build.

### Integration role
- Acts as the central registration point for manual RHI test suite coverage.
- Ensures all scenario-specific manual tests are discoverable and buildable from one parent node in the test tree.
- The widgets-gated block keeps feature-specific test inclusion aligned with configured Qt build capabilities.

### Risks / maintenance concerns
- Fragile to directory renames/removals: stale `add_subdirectory` entries will break configuration.
- Coverage drift risk: new RHI test folders require explicit addition here; omission silently excludes them from builds.
- Feature-gated paths (`QT_FEATURE_widgets`) can hide regressions in widget-integrated RHI code when widgets are disabled in CI/build variants.

### Study notes
- To map full manual RHI coverage, inspect each listed subdirectory’s own `CMakeLists.txt` and source targets.
- Compare this list with actual folder contents to detect unregistered/manual-only test projects.
- Verify whether CI exercises any of these manual targets or if they are purely developer-invoked.

