# Research: sources/desktop/mutter/mtk/meson.build

Source group: `group-011577-1b09783fe8e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/mtk/meson.build`

### Purpose
Defines Meson build configuration scaffolding for the `mtk` component: include paths, compile-time defines, package dependencies, and then delegates to the `mtk/` subdirectory for actual targets.

### Important symbols / configuration
- `mtk_includesubdir`, `mtk_includedir`: Compute install/include layout under `pkgname/mtk`.
- `mtk_includepath`: Local include dirs (`.` and `mtk`).
- `mtk_includes`: Aggregates `mtk_includepath` with `top_includepath` for consumers.
- `mtk_c_args`:
  - `MTK_SYSCONFDIR` set from `prefix / sysconfdir` at configure time.
  - `MTK_COMPILATION=1` likely gates internal header visibility/exports.
  - `G_LOG_DOMAIN="Mtk"` scopes GLib logging.
- `mtk_pkg_deps`: Core deps (`glib`, `gobject`, `gio`, `graphene`, `pixman`).
- Conditional dep: adds `x11_dep` when `have_xwayland` is true.
- `mtk_deps`: Combines package deps plus `m_dep` (math lib linkage).
- `subdir('mtk')`: hands off to nested Meson file where targets are defined.

### Dependencies
- Internal Meson vars expected from parent scope: `pkgname`, `includedir`, `top_includepath`, `prefix`, `sysconfdir`, `have_xwayland`, `m_dep`, and all `*_dep` dependency objects.
- External libraries: GLib stack, Graphene, Pixman, optional X11, libm.

### Integration role
Acts as a boundary layer between top-level project configuration and `mtk` implementation build files. It centralizes shared include/define/dependency settings so downstream `mtk` targets can consume consistent build metadata.

### Risks
- Parent-scope variable coupling is high; missing/renamed vars will break configure.
- `MTK_SYSCONFDIR` compile-time embedding may reduce runtime flexibility.
- Conditional `x11_dep` can create feature-dependent ABI/build differences.
- Nested dependency list shape (`mtk_pkg_deps` inside `mtk_deps`) relies on Meson list flattening semantics; misuse elsewhere could cause subtle errors.

### Study notes
- Verify where `mtk_includedir` is used (install headers vs internal includes).
- Trace `MTK_COMPILATION` usage in headers to understand public/private API boundaries.
- Check `subdir('mtk')` targets for how `mtk_deps` and `mtk_c_args` are applied (library vs objects vs tests).
- Confirm `have_xwayland` origin to map feature matrix across builds.

