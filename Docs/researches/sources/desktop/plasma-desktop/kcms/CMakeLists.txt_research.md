# Research: sources/desktop/plasma-desktop/kcms/CMakeLists.txt

Source group: `group-011860-a24094d3c673`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/CMakeLists.txt`

**Purpose**
- Top-level build orchestration for Plasma Desktop KCMs (System Settings modules) under `kcms/`.
- Defines which KCM subdirectories are always built vs conditionally included by feature/platform flags.

**Important symbols/configuration**
- `remove_definitions(...)` removes strict Qt compile defines for this subtree.
- Feature/dep gates:
- `if(X11_Xkb_FOUND AND XCB_XKB_FOUND)` → include `keyboard`.
- `if (TARGET SDL2::SDL2)` → include `gamecontroller`.
- `if (KF6Baloo_FOUND)` → include `baloo`.
- `if (BUILD_KCM_MOUSE_KWIN_WAYLAND OR BUILD_KCM_MOUSE_X11)` → include `mouse`.
- `if (BUILD_KCM_TOUCHPAD_KWIN_WAYLAND OR BUILD_KCM_TOUCHPAD_X11)` → include `touchpad`.
- `if(BUILD_KCM_TABLET)` → include `tablet`.
- Always-on modules include: `access`, `dateandtime`, `ksplash`, `landingpage`, `keys`, `ksmserver`, `desktoppaths`, `activities`, `recentFiles`, `kded`, `runners`, `spellchecking`, `qtquicksettings`, `touchscreen`, `workspaceoptions`, `solid_actions`, plus `libkwindevices`.

**Dependencies**
- CMake feature detection/targets from external stacks: X11/XKB/XCB, SDL2, KF6 Baloo.
- Internal dependency graph is modular via `add_subdirectory(...)`.

**Integration role**
- Acts as the control plane for KCM build composition in Plasma Desktop.
- Encodes portability and optional functionality policy by desktop/session/input stack availability.

**Risks**
- Conditional build drift: modules silently missing if detection flags are wrong/misconfigured.
- Platform skew: different builds can expose different System Settings surfaces.
- The global `remove_definitions(...)` may mask stricter Qt checks expected elsewhere.

**Study notes**
- To understand a specific KCM’s runtime behavior, follow into its subdirectory `CMakeLists.txt` and plugin metadata.
- For packaging/debugging “missing KCM” issues, map them first to these conditionals and corresponding `*_FOUND` / `BUILD_*` toggles.

---

### FILE: `sources/desktop/plasma-desktop/kcms/PURPOSE`

**Purpose**
- Defines product scope boundaries for System Settings in KDE Plasma.

**Important symbols/configuration**
- Conceptual classification only (no code symbols):
- “Is”: desktop configuration, user system configuration.
- “Is not”: application configuration, system administration/configuration, utilities/tools.
- Cross-environment guidance: use existing equivalents in other environments; KDE should not need those external equivalents.

**Dependencies**
- Policy-level dependency on clear ownership between System Settings and other config/admin tools.

**Integration role**
- Serves as architectural intent for deciding whether a KCM belongs in this tree.
- Likely guides maintainers when adding/removing modules like those listed in `kcms/CMakeLists.txt`.

**Risks**
- Boundary ambiguity can still cause overlap with app settings or admin tooling.
- Without enforcement tooling, scope can erode over time through incremental additions.

**Study notes**
- Use this file as a gate during module proposal/review: “user desktop/system config” should be the acceptance test.
- Pair with per-module metadata and UI placement to detect scope violations early.

