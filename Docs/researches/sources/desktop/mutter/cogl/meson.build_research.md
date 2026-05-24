# Research: sources/desktop/mutter/cogl/meson.build

Source group: `group-011542-b712f5fa900b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/mutter/cogl/meson.build](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/cogl/meson.build)

**Purpose**
- Defines Cogl’s Meson-side build contract: include paths, dependency sets, compile defines, debug flags, and then delegates actual target definitions to `subdir('cogl')`.

**Important symbols / configuration**
- `cogl_includesubdir`, `cogl_includedir`, `cogl_srcdir`: install/include layout and source root for Cogl.
- `cogl_includepath`: includes MTK headers plus local `.` and `cogl` include dirs.
- `cogl_pkg_deps` vs `cogl_pkg_private_deps`: public pkg-config-facing deps vs private link-time deps.
- Feature-gated deps:
  - `have_profiler` → `libsysprof_capture_dep` (private)
  - `have_egl` → `egl_dep`
  - `have_gl` → `gl_dep`
  - `have_gles2` → `gles2_dep`
- `cogl_c_args`:
  - Always defines `COGL_LOCALEDIR` and `COGL_COMPILATION`.
  - Conditionally defines `COGL_GL_LIBNAME` / `COGL_GLES2_LIBNAME`.
- Debug define path:
  - Adds `-DCOGL_ENABLE_DEBUG` only when `buildtype != 'plain'` and Meson `debug` option is enabled.
  - Filtered through `cc.get_supported_arguments(...)` for compiler compatibility.

**Dependencies**
- Core public deps: GLib/GIO/GObject, Graphene, Wayland server, plus EGL/GL/GLES2 when enabled.
- Private deps: gmodule-no-export, mutter MTK library, optional sysprof capture.
- `m_dep` is always included in `cogl_deps` (math linkage support).

**Integration role**
- Acts as a pre-target staging layer: centralizes feature-conditional dependency and macro setup for all targets created in the nested `cogl/` subdirectory.
- Ensures downstream compile units receive consistent platform/API capability defines.

**Risks / edge cases**
- `have_gl` and `have_gles2` can both add defines/deps; if downstream code assumes exclusivity, dual-enable builds may expose ambiguous backend behavior.
- Debug macro depends on both Meson `buildtype` and `debug`; “plain + debug=true” intentionally suppresses `COGL_ENABLE_DEBUG`, which may surprise maintainers.
- Macro values (`gl_libname`, `gles2_libname`, `localedir`) must stay synchronized with runtime/linker expectations; mismatch can break dynamic loading or localization paths.

**Study notes**
- Next file to inspect for concrete effect is the nested `cogl/meson.build` (targets, sources, install/export behavior).
- Trace where `have_gl`, `have_gles2`, `have_egl`, and `have_profiler` are set in higher-level Meson files to understand valid backend combinations.

