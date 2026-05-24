# Research: sources/desktop/mutter/src/compositor/plugins/meson.build

Source group: `group-011641-8e3176a85522`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/compositor/plugins/default.c`

- **Purpose**: Implements Mutter’s built-in compositor plugin (`MetaDefaultPlugin`) for core visual effects and startup wiring: map/minimize/destroy/resize animations, workspace switching animation, tile preview overlay, monitor background actors, and backend keymap initialization/reset handling.
- **Important symbols/config**:
  - `Animation` enum + `animation_durations[]` control per-effect timing.
  - `MUTTER_DEBUG_DISABLE_ANIMATIONS=1` disables all animation durations via `get_animation_duration()`.
  - `MetaDefaultPluginPrivate`: workspace switch timelines/actors, background group, cached `MetaKeymapDescription`.
  - `ActorPrivate` qdata (`ACTOR_DATA_KEY`): per-window timelines, original parent during workspace switch, resize clone snapshot.
  - `DisplayTilePreview` qdata (`DISPLAY_TILE_PREVIEW_DATA_KEY`): singleton per-display blue semi-transparent preview actor.
  - Plugin vfuncs wired in class init: `start`, `map`, `minimize`, `size_change`, `size_changed`, `destroy`, `switch_workspace`, preview show/hide, and kill handlers.
- **Dependencies**:
  - Mutter compositor/window/backends (`MetaPlugin`, `MetaDisplay`, `MetaCompositor`, `MetaWindowActor`, `MetaBackend`, monitor manager, background actors/content).
  - Clutter actor/timeline/transition APIs for animations.
  - GLib/GObject qdata, signals, memory helpers, GDBus.
  - System bus `org.freedesktop.locale1` for XKB-ish fields (`X11Layout`, `X11Variant`, etc.) used to build `MetaKeymapDescription`.
- **Integration role**:
  - Loaded as a plugin module, called by compositor lifecycle via `MetaPluginClass` hooks.
  - Inserts background group under window group and refreshes per monitor change.
  - Drives workspace transition by temporarily reparenting actors and restoring them on timeline stop.
  - Coordinates effect completion callbacks (`meta_plugin_*_completed`) so compositor state machine advances.
  - Provides interactive tile preview actor placement relative to target window.
- **Risks / code-quality notes**:
  - `on_destroy_effect_stopped()` does not `g_free(data)` unlike other effect callbacks: likely small leak per destroy effect.
  - `kill_window_effects()` cancels minimize/map/destroy only; resize timeline (`tml_size_changed`) is not explicitly canceled.
  - `get_actor_private()` reads qdata before quark initialization (first call uses quark `0` then initializes); works in practice but ordering is awkward.
  - `init_keymap()` uses synchronous DBus calls with a 100ms timeout; failure path logs warning and skips setup (graceful but potentially flaky on slow/loaded systems).
  - Workspace animation reparents window actors; correctness depends on `orig_parent` tracking and stop callback always firing.
- **Study notes**:
  - Good reference for Mutter plugin-vfunc contract and required completion-callback discipline.
  - Resize path (`size_change` + `size_changed`) demonstrates clone-based visual continuity with freeze/thaw.
  - Background handling here is intentionally synthetic (seeded random solid colors + vignette), useful for compositor test/demo behavior.

## `sources/desktop/mutter/src/compositor/plugins/meson.build`

- **Purpose**: Builds and installs the default compositor plugin as a shared module.
- **Important symbols/config**:
  - `default_plugin_c_args`: `-fPIC`, `G_LOG_DOMAIN="mutter"`, `GETTEXT_PACKAGE`.
  - `shared_module('default', sources: ['default.c'], install_dir: pkglibdir / 'plugins', install_rpath: pkglibdir, install: true)`.
- **Dependencies**:
  - `glib_dep`
  - `gsettings_desktop_schemas_dep`
  - `libmutter_clutter_dep`
  - plus `mutter_includes` include dirs.
- **Integration role**:
  - Produces runtime-loadable module `default` in Mutter’s plugin directory, with RPATH set to find required libs in `pkglibdir`.
- **Risks / packaging notes**:
  - RPATH/install-dir coupling means runtime loading depends on expected `pkglibdir` layout.
  - Dependency set is minimal and explicit; mismatched ABI with Mutter/Clutter would surface at module load time.
- **Study notes**:
  - Confirms plugin architecture is dynamic-module based, not statically linked into compositor core.

