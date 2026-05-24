# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/meson.build

Source group: `group-024929-6edcec7d97f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/meson.build`

### Purpose
Controls optional external plugin subprojects under `ext/`, with special handling for `libsoup` because `soup` and `adaptivedemux2` may either hard-link or runtime-load (`dlopen`) the library depending on platform and `default_library` mode.

### Important symbols / configuration
- `soup-version` option (`auto|2|3`): selects preferred libsoup major.
- `default_library`: drives linked-vs-dlopen behavior on UNIX.
- `soup_linked_target`: true on Windows or non-`shared` default; implies direct link.
- `soup-lookup-dep`: forces dependency lookup even for dlopen scenarios; OR’ed with `soup_linked_target`.
- `soup_required`: true if `soup` or `adaptivedemux2` is explicitly enabled.
- `libsoup2_dep`, `libsoup3_dep`: resolved in priority order (`2` first in `auto`, then `3` if `2` missing).
- `soup_linked_target_deps` / `soup_linked_target_args`:
  - `-DLINK_SOUP=3` when linking libsoup-3.0
  - `-DLINK_SOUP=2` when linking libsoup-2.4
- Darwin-only dlopen workaround:
  - Populates `soup_dlopen_target_deps` and `install_rpath` to make runtime loading work.
  - Uses `@loader_path/..` for internal deps, otherwise dep `libdir`.

### Dependencies
- External:
  - `libsoup-2.4 >= 2.48`
  - `libsoup-3.0` (`allow_fallback: true`, `tests=false` for fallback build)
- Build-system/environment factors:
  - `host_system`, `subsystem`
  - Meson feature options (`enabled/allowed` checks)

### Integration role
- Defines global dependency/linking variables likely consumed by `ext/soup` and `ext/adaptivedemux2` subdirs.
- Then includes many plugin directories via `subdir(...)`, making this file the top-level dispatcher for `ext` plugin builds.

### Risks / edge cases
- Behavior matrix is subtle (Windows vs UNIX, static/shared/both), so mis-set options can cause missing libsoup linkage or unexpected runtime loading mode.
- `auto` prefers libsoup2 before libsoup3; projects expecting v3-first behavior may be surprised.
- Darwin `install_rpath` hack is fragile and platform-specific; wrong rpath can break runtime plugin loading.
- `soup_required`/`allowed` gating may silently skip dependency resolution unless feature flags are explicitly enabled.

### Study notes
- Trace where `soup_linked_target_deps`, `soup_dlopen_target_deps`, and `-DLINK_SOUP=*` are consumed in `ext/soup` and `ext/adaptivedemux2` build files.
- Review Meson options definitions for `soup`, `adaptivedemux2`, `soup-version`, and `soup-lookup-dep` to understand default behavior.
- Verify runtime loading paths on macOS and compare with Linux behavior (where rpath hack is not applied here).

