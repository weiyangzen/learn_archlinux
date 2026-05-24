# Research: sources/graphics/wayland/protocol/generate-shm-formats.py

Source group: `group-022260-2f8b511d3efc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/protocol/.gitignore`
- **Purpose:** Excludes generated/validation artifacts from VCS.
- **Important symbols/configuration:** Ignores `wayland.html` and `.wayland.xml.valid`.
- **Dependencies:** Implies tooling that generates HTML docs and XML validation markers.
- **Integration role:** Keeps protocol source tree clean while allowing reproducible generated outputs locally/CI.
- **Risks:** If build tooling changes output filenames, stale generated files may start polluting commits.
- **Study notes:** Track this alongside doc-generation/validation scripts to ensure ignore rules match current outputs.

### `sources/graphics/wayland/protocol/generate-shm-formats.py`
- **Purpose:** Synchronizes `wl_shm.format` entries in `wayland.xml` with `libdrm`’s `drm_fourcc.h`.
- **Important symbols/configuration:** `CC`, `PKG_CONFIG`, `drm_format_to_wl()`, `ident_list`, `descriptions`, `formats`; special-cases `argb8888=0` and `xrgb8888=1`.
- **Dependencies:** Python 3, `lxml` (for `sourceline`), `pkg-config`, C compiler, `libdrm` headers.
- **Integration role:** Canonical bridge between kernel/DRM fourcc definitions and Wayland core protocol enum values; appends new `<entry>` lines directly after last existing enum entry.
- **Risks:** Fails hard on any mismatch between existing XML and `drm_fourcc.h`; depends on include path heuristics (`.../libdrm`); order/formatting changes can create noisy diffs.
- **Study notes:** Key design is compiling a tiny C program to evaluate macro values accurately instead of parsing macro expressions in Python.

### `sources/graphics/wayland/protocol/tests.xml`
- **Purpose:** Build-time test protocol definition for FD passing behavior.
- **Important symbols/configuration:** Protocol `build_time_wayland_tests`; interface `fd_passer` v2; events `pre_fd`/`fd`; request `conjoin` since v2.
- **Dependencies:** Consumed by Wayland protocol scanner/tests; relies on XML schema from `wayland.dtd`.
- **Integration role:** Minimal protocol fixture used to validate fd transport semantics and leak-related scenarios.
- **Risks:** Test-only protocol could drift from runtime behavior assumptions if scanner/runtime semantics evolve.
- **Study notes:** Good compact example of object args (`interface="fd_passer"`), `fd` args, and `since` versioning.

### `sources/graphics/wayland/protocol/wayland.dtd`
- **Purpose:** DTD schema constraining valid Wayland protocol XML structure.
- **Important symbols/configuration:** Element grammar for `protocol/interface/request/event/enum/entry/arg/description`; attributes like `since`, `deprecated-since`, `bitfield`, `allow-null`, `frozen`.
- **Dependencies:** XML validation tools and parser support for DTD.
- **Integration role:** Contract layer for protocol XML authoring and validation before code generation.
- **Risks:** DTD is permissive (`CDATA`-heavy), so many semantic constraints are enforced outside DTD by scanner/tooling.
- **Study notes:** Use this to quickly understand allowed tags/attrs; semantic meaning (e.g., lifecycle/version rules) lives in protocol text and implementation, not just schema.

### `sources/graphics/wayland/protocol/wayland.xml`
- **Purpose:** Main Wayland core protocol specification used to generate client/server bindings and protocol docs.
- **Important symbols/configuration:** Protocol `wayland`; many versioned interfaces (`wl_display`, `wl_registry`, `wl_surface`, `wl_seat`, etc.); lifecycle markers (`type="destructor"`, `new_id`, `delete_id`); `since`/`deprecated-since`; `frozen="true"` interfaces; `wl_shm.format` enum synchronized from DRM.
- **Dependencies:** Wayland scanner/toolchain, runtime libs, and external specs referenced in descriptions (notably DRM fourcc semantics).
- **Integration role:** Source of truth for wire ABI and behavior contracts between compositor and clients; governs compatibility via interface version negotiation.
- **Risks:** Large high-churn file is merge-conflict-prone; manual edits to generated-ish areas (especially `wl_shm.format`) can break sync tooling; subtle behavior changes in prose can create ABI/interop regressions despite schema-valid XML.
- **Study notes:** Focus first on object lifecycle and state model: `wl_display`/`wl_registry` discovery, `wl_surface.commit` double-buffering + content update semantics, then input (`wl_pointer`/`wl_keyboard`/`wl_touch`) and data transfer (`wl_data_*`) version deltas.

