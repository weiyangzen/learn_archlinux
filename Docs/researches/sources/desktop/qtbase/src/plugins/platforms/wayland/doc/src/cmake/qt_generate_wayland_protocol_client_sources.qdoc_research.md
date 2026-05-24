# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/doc/src/cmake/qt_generate_wayland_protocol_client_sources.qdoc

Source group: `group-014607-641d36e98902`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/doc/src/cmake/qt_generate_wayland_protocol_client_sources.qdoc`

### Purpose
Documents the Qt CMake command `qt_generate_wayland_protocol_client_sources`, which generates client-side C/C++ bindings from Wayland protocol XML using `wayland-scanner` and `qtwaylandscanner`, and attaches generated sources to a target.

### Important symbols / configuration
- Command: `qt_generate_wayland_protocol_client_sources(target ... FILES file1.xml [...])`
- Package/component requirement:
  - `find_package(Qt6 REQUIRED COMPONENTS WaylandClient)`
- Options:
  - `PUBLIC_CODE` / `PRIVATE_CODE` (added in Qt 6.8), mapped to `wayland-scanner` `public-code` / `private-code`
  - `NO_INCLUDE_CORE_ONLY` toggles scanner include behavior
- Version/policy behavior:
  - Before Qt 6.12: default was `PUBLIC_CODE`
  - Qt 6.12+ with `qt_cmake_policy_qtp0006` set to `NEW`: default becomes `PRIVATE_CODE`
  - Doc strongly recommends `PRIVATE_CODE`
- Include behavior:
  - Default uses `--include-core-only` -> `wayland-client-core.h`
  - `NO_INCLUDE_CORE_ONLY` switches to `wayland-client.h`

### Dependencies
- External tools: `wayland-scanner`, `qtwaylandscanner`
- Qt build ecosystem: Qt6 CMake package, `WaylandClient` component
- Related API/doc linkage:
  - `qt_generate_wayland_protocol_server_sources` (server/compositor counterpart)
  - Mentions Qt examples (`Custom Shell`, `Custom Extension`)

### Integration role
- Sits in Qt’s Wayland CMake documentation (`cmake-commands-qtwaylandclient` group).
- Encodes expected build-system contract for consumers generating client protocol bindings.
- Clarifies migration-sensitive defaults around symbol visibility and policy (`QTP0006`), reducing ambiguity across Qt versions.

### Risks / caveats
- `NO_INCLUDE_CORE_ONLY` is explicitly discouraged:
  - May introduce build-time conflicts due to precompiled core protocol content in `wayland-client.h`
  - Potential header/version conflicts (example given: older Vulkan headers)
- Visibility default changes across versions/policy can cause ABI/export differences if not set explicitly.
- If teams rely on old defaults (`PUBLIC_CODE`), upgrading to Qt 6.12+ with NEW policy may silently alter behavior unless pinned.

### Study notes
- For stable builds across Qt versions, explicitly choose `PRIVATE_CODE` or `PUBLIC_CODE` instead of relying on defaults.
- Treat `NO_INCLUDE_CORE_ONLY` as opt-in only for concrete type needs absent from `wayland-client-core.h`.
- Cross-reference this doc with actual CMake policy docs (`qt_cmake_policy_qtp0006`) and server-side generator docs when auditing full Wayland protocol pipeline.

