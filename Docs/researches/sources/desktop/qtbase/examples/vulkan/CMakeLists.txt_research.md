# Research: sources/desktop/qtbase/examples/vulkan/CMakeLists.txt

Source group: `group-013584-a62b6d957899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/vulkan/CMakeLists.txt`

**Purpose**
- Registers Vulkan example subprojects for CMake-based Qt builds, with feature-gated inclusion.

**Important symbols / configuration**
- `qt_internal_add_example(hellovulkantriangle)`: always included.
- `if(TARGET Qt6::Widgets) ... hellovulkanwidget`: included only when Widgets target exists.
- `if(TARGET Qt6::Concurrent AND TARGET Qt6::Widgets) ... hellovulkancubes`: included only when both Concurrent and Widgets targets exist.

**Dependencies**
- Build-system dependency on Qt’s internal CMake API (`qt_internal_add_example`).
- Optional module/target dependencies:
  - `Qt6::Widgets` for `hellovulkanwidget`
  - `Qt6::Concurrent` + `Qt6::Widgets` for `hellovulkancubes`

**Integration role**
- Acts as the top-level example dispatcher for Vulkan examples under CMake, ensuring module-aware example selection.

**Risks / caveats**
- Uses internal Qt CMake function; behavior may be tied to Qt’s internal build conventions.
- Target-name checks assume canonical imported target names (`Qt6::...`); custom/partial environments may exclude examples unexpectedly.

**Study notes**
- Compare gating logic with qmake counterpart (`vulkan.pro`) to verify parity across build systems.
- Confirm whether downstream packaging expects all examples or only conditionally available ones.

---

## `sources/desktop/qtbase/examples/vulkan/vulkan.pro`

**Purpose**
- Defines the qmake subdirs project for Vulkan examples, mirroring conditional inclusion by available Qt modules.

**Important symbols / configuration**
- `TEMPLATE = subdirs`: aggregate project containing child example dirs.
- `SUBDIRS = hellovulkantriangle`: always built.
- `qtHaveModule(widgets) { SUBDIRS += hellovulkanwidget ... }`: widget example gated on Widgets module.
- `qtHaveModule(concurrent): SUBDIRS += hellovulkancubes`: cubes example additionally gated on Concurrent, nested under Widgets gate.

**Dependencies**
- qmake feature checks via `qtHaveModule(...)`.
- Optional module dependencies:
  - `widgets` for `hellovulkanwidget`
  - `concurrent` + `widgets` for `hellovulkancubes`

**Integration role**
- qmake-era equivalent of the CMake file; keeps example availability consistent for legacy qmake builds.

**Risks / caveats**
- Dual build-system maintenance risk: CMake and qmake logic can drift if updated independently.
- Nested condition means `hellovulkancubes` is impossible without Widgets even if Concurrent exists (intentional but easy to miss).

**Study notes**
- Validate one-to-one mapping against `CMakeLists.txt` during migrations/deprecations.
- If qmake support is being phased out, this file is a likely simplification/removal candidate later.

